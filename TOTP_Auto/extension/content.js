(() => {

    // ============================================================
    // 1. 再次检测当前域名
    // ============================================================

    const hostname = window.location.hostname;
    const port = window.location.port;
    const pathname = window.location.pathname;
    
    console.log("[TOTP] 当前地址:", window.location.href);
    
    if (
        hostname !== "logincas.tp-link.com" ||
        port !== "8443" ||
        !pathname.startsWith("/login")
    ) {
        console.log("[TOTP] 非目标登录页面，不执行");
        return;
    }

    // ============================================================
    // 2. 创建验证码窗口
    // ============================================================

    const box = document.createElement("div");

    box.id = "totp-auto-popup";

    box.innerHTML = `
        <div id="totp-header">
            <span>🔐 动态验证码</span>
            <button id="totp-close">×</button>
        </div>

        <div id="totp-code">
            ------
        </div>

        <div id="totp-time">
            正在获取...
        </div>

        <div id="totp-status">
            正在连接本地 TOTP 服务
        </div>

        <div id="totp-copy">
            点击验证码复制
        </div>
    `;


    // ============================================================
    // 3. 设置窗口样式
    // ============================================================

    box.style.position = "fixed";
    box.style.top = "20px";
    box.style.right = "20px";
    box.style.width = "260px";

    box.style.background = "#ffffff";
    box.style.color = "#222222";

    box.style.border = "1px solid #dddddd";
    box.style.borderRadius = "12px";

    box.style.boxShadow =
        "0 8px 30px rgba(0,0,0,0.20)";

    box.style.zIndex = "2147483647";

    box.style.fontFamily =
        "Arial, Helvetica, sans-serif";

    box.style.padding = "0";

    box.style.overflow = "hidden";


    // ============================================================
    // 4. Header
    // ============================================================

    const header = box.querySelector("#totp-header");

    header.style.display = "flex";
    header.style.justifyContent = "space-between";
    header.style.alignItems = "center";

    header.style.padding = "10px 14px";

    header.style.background = "#f5f5f5";

    header.style.fontSize = "14px";
    header.style.fontWeight = "bold";


    // ============================================================
    // 5. Close按钮
    // ============================================================

    const closeButton =
        box.querySelector("#totp-close");

    closeButton.style.border = "none";
    closeButton.style.background = "transparent";

    closeButton.style.fontSize = "22px";
    closeButton.style.cursor = "pointer";

    closeButton.style.lineHeight = "1";

    closeButton.addEventListener(
        "click",
        () => {
            box.remove();
        }
    );


    // ============================================================
    // 6. 验证码
    // ============================================================

    const codeElement =
        box.querySelector("#totp-code");

    codeElement.style.textAlign = "center";

    codeElement.style.fontSize = "36px";
    codeElement.style.fontWeight = "bold";

    codeElement.style.letterSpacing = "6px";

    codeElement.style.padding =
        "18px 5px 8px";

    codeElement.style.cursor = "pointer";

    codeElement.title = "点击复制验证码";


    // ============================================================
    // 7. 剩余时间
    // ============================================================

    const timeElement =
        box.querySelector("#totp-time");

    timeElement.style.textAlign = "center";

    timeElement.style.fontSize = "14px";

    timeElement.style.padding =
        "0 10px 8px";


    // ============================================================
    // 8. 状态
    // ============================================================

    const statusElement =
        box.querySelector("#totp-status");

    statusElement.style.textAlign = "center";

    statusElement.style.fontSize = "12px";

    statusElement.style.padding =
        "0 10px 8px";

    statusElement.style.opacity = "0.7";


    // ============================================================
    // 9. Copy提示
    // ============================================================

    const copyElement =
        box.querySelector("#totp-copy");

    copyElement.style.textAlign = "center";

    copyElement.style.fontSize = "11px";

    copyElement.style.padding =
        "8px 10px 12px";

    copyElement.style.opacity = "0.5";


    // ============================================================
    // 10. 插入页面
    // ============================================================

    document.documentElement.appendChild(box);


    // ============================================================
    // 11. 请求验证码
    // ============================================================

    function getTotp() {

        chrome.runtime.sendMessage(
            {
                action: "getTotp"
            },

            response => {

                if (
                    chrome.runtime.lastError
                ) {

                    console.error(
                        chrome.runtime.lastError
                    );

                    statusElement.textContent =
                        "扩展通信失败";

                    return;
                }


                if (
                    !response ||
                    !response.ok
                ) {

                    codeElement.textContent =
                        "ERROR";

                    timeElement.textContent =
                        "--";

                    statusElement.textContent =
                        "无法连接 TOTP 服务";

                    return;
                }


                // 更新验证码
                codeElement.textContent =
                    response.code;


                // 更新剩余时间
                timeElement.textContent =
                    "剩余 " +
                    response.remaining +
                    " 秒";


                statusElement.textContent =
                    "TOTP 服务正常";


                // 保存剩余时间
                remaining =
                    response.remaining;
            }
        );
    }


    // ============================================================
    // 12. 每秒刷新
    // ============================================================

    let remaining = 30;

    getTotp();

    const timer = setInterval(() => {

        remaining--;

        if (remaining < 1) {

            // 到期后重新向 Python 请求
            getTotp();

        } else {

            timeElement.textContent =
                "剩余 " +
                remaining +
                " 秒";
        }

    }, 1000);


    // ============================================================
    // 13. 点击验证码复制
    // ============================================================

    codeElement.addEventListener(
        "click",
        async () => {

            const code =
                codeElement.textContent;

            if (
                !/^\d{6}$/.test(code)
            ) {
                return;
            }

            try {

                await navigator.clipboard.writeText(
                    code
                );

                copyElement.textContent =
                    "✓ 已复制";

                setTimeout(() => {

                    copyElement.textContent =
                        "点击验证码复制";

                }, 1500);

            } catch (error) {

                console.error(
                    "复制失败:",
                    error
                );

                copyElement.textContent =
                    "复制失败";
            }
        }
    );


    // ============================================================
    // 14. 页面关闭时清理定时器
    // ============================================================

    window.addEventListener(
        "beforeunload",
        () => {
            clearInterval(timer);
        }
    );

})();
