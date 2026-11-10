chrome.runtime.onMessage.addListener(
    (message, sender, sendResponse) => {

        // 只处理 getTotp 请求
        if (message.action !== "getTotp") {
            return;
        }

        fetch("http://127.0.0.1:8765/totp")
            .then(response => {

                if (!response.ok) {
                    throw new Error(
                        "HTTP错误: " + response.status
                    );
                }

                return response.json();
            })

            .then(data => {

                sendResponse({
                    ok: true,
                    code: data.code,
                    remaining: data.remaining
                });

            })

            .catch(error => {

                console.error(
                    "TOTP服务器连接失败:",
                    error
                );

                sendResponse({
                    ok: false,
                    error: error.message
                });

            });

        // 异步响应必须返回 true
        return true;
    }
);
