/* Select matching DNS groups after authentication, before opening IPCP. */
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
#include <arpa/inet.h>
#include "pppd.h"
#include "fsm.h"
#include "ipcp.h"

char pppd_version[] = VERSION;

static void choose_dns(void *unused, int phase)
{
    int descriptors[2], status = 0;
    pid_t child, waited;
    char pid_text[32], line[128] = {0}, first[32], second[32], extra[2];
    struct in_addr primary, secondary;
    FILE *input;
    (void)unused;
    if (phase != PHASE_NETWORK)
        return;
    if (pipe(descriptors) != 0)
        fatal("DNS rotation: pipe failed: %m");
    snprintf(pid_text, sizeof(pid_text), "%ld", (long)getpid());
    child = fork();
    if (child < 0)
        fatal("DNS rotation: fork failed: %m");
    if (child == 0) {
        close(descriptors[0]);
        if (dup2(descriptors[1], STDOUT_FILENO) < 0)
            _exit(126);
        close(descriptors[1]);
        signal(SIGALRM, SIG_DFL);
        alarm(15);
        execl("/usr/local/sbin/ppp-dns-rotate.py", "ppp-dns-rotate.py",
              "--ipcp", pid_text, ifname, (char *)NULL);
        _exit(127);
    }
    close(descriptors[1]);
    input = fdopen(descriptors[0], "r");
    if (input == NULL) {
        close(descriptors[0]);
        kill(child, SIGKILL);
        fatal("DNS rotation: fdopen failed: %m");
    }
    if (fgets(line, sizeof(line), input) == NULL)
        line[0] = '\0';
    fclose(input);
    do {
        waited = waitpid(child, &status, 0);
    } while (waited < 0 && errno == EINTR);
    if (waited != child || !WIFEXITED(status) || WEXITSTATUS(status) != 0 ||
        sscanf(line, "%31s %31s %1s", first, second, extra) != 2 ||
        inet_pton(AF_INET, first, &primary) != 1 ||
        inet_pton(AF_INET, second, &secondary) != 1)
        fatal("DNS rotation failed for %s; closing PPP session", ifname);
    ipcp_allowoptions[0].dnsaddr[0] = primary.s_addr;
    ipcp_allowoptions[0].dnsaddr[1] = secondary.s_addr;
    notice("DNS rotation %s primary=%s secondary=%s", ifname, first, second);
}

void plugin_init(void)
{
    add_notifier(&phasechange, choose_dns, NULL);
}
