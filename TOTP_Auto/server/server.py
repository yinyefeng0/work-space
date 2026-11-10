from flask import Flask, jsonify
import pyotp
import time

app = Flask(__name__)

# ============================================================
# 在这里填写你的 TOTP Secret
# ============================================================
TOTP_SECRET = "EPZBAEP2YTR6IFJD"

totp = pyotp.TOTP(TOTP_SECRET)


@app.route("/totp", methods=["GET"])
def get_totp():
    """
    返回当前 TOTP 和剩余有效时间
    """

    now = int(time.time())

    code = totp.now()

    # TOTP 默认 30 秒一个周期
    remaining = 30 - (now % 30)

    return jsonify({
        "ok": True,
        "code": code,
        "remaining": remaining
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "ok": True,
        "message": "TOTP server is running"
    })


if __name__ == "__main__":

    print("=" * 50)
    print("TOTP Local Server")
    print("=" * 50)
    print("服务地址: http://127.0.0.1:8765")
    print("TOTP接口: http://127.0.0.1:8765/totp")
    print("=" * 50)

    # 只监听本机，不允许局域网/公网访问
    app.run(
        host="127.0.0.1",
        port=8765,
        debug=False
    )
