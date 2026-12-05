using System;
using System.Diagnostics;
using System.IO;
using System.ServiceProcess;

sealed class StuntmanService : ServiceBase
{
    private Process worker;
    private volatile bool stopping;

    public StuntmanService()
    {
        ServiceName = "LabStun";
        AutoLog = false;
    }

    protected override void OnStart(string[] args)
    {
        string releaseDirectory = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "release");
        var startInfo = new ProcessStartInfo
        {
            FileName = Path.Combine(releaseDirectory, "stunserver.exe"),
            Arguments = "--mode basic --family 4 --protocol udp --primaryinterface 30.0.0.100 --primaryport 3479 --altport 3480 --ddp --verbosity 2",
            WorkingDirectory = releaseDirectory,
            UseShellExecute = false,
            CreateNoWindow = true
        };
        worker = new Process { StartInfo = startInfo, EnableRaisingEvents = true };
        worker.Exited += OnWorkerExit;
        worker.Start();
    }

    private void OnWorkerExit(object sender, EventArgs args)
    {
        if (!stopping)
            Environment.Exit(1);
    }

    protected override void OnStop()
    {
        stopping = true;
        if (!worker.HasExited)
        {
            worker.Kill();
            worker.WaitForExit(5000);
        }
        worker.Dispose();
    }

    public static void Main()
    {
        ServiceBase.Run(new StuntmanService());
    }
}
