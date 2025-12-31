#!/usr/bin/env python3
"""
简单脚本：使用 LsyiotYs7API.get_live_address 获取直播地址

用法示例:
    python scripts/get_live_address.py --device C78957921 --channel 1 --protocol 2

请把 APP_KEY 和 APP_SECRET 替换为你的应用凭证。
"""
import argparse
from lsyiot_ys7_sdk.api import LsyiotYs7API

# 在此处填写你的 appKey / appSecret
APP_KEY = "APP_KEY"
APP_SECRET = "APP_SECRET"


def main():
    parser = argparse.ArgumentParser(description="获取萤石直播地址")
    parser.add_argument("--device", "-d", required=True, help="设备序列号")
    parser.add_argument("--channel", "-c", type=int, default=1, help="通道号 (默认:1)")
    parser.add_argument(
        "--protocol",
        "-p",
        type=int,
        choices=[1, 2, 3, 4],
        default=1,
        help="协议: 1=ezopen,2=hls,3=rtmp,4=flv (默认:1)",
    )
    parser.add_argument("--quality", type=int, choices=[1, 2], help="清晰度 (可选)")

    args = parser.parse_args()

    api = LsyiotYs7API(APP_KEY, APP_SECRET)

    try:
        # 可选：提前获取并缓存 access_token
        api.get_access_token()

        res = api.get_live_address(
            device_serial=args.device,
            channel_no=args.channel,
            protocol=args.protocol,
            quality=args.quality,
        )

        # LiveAddress 实体通常包含 `url` 字段，若无则打印整个对象
        url = getattr(res, "url", None) or getattr(res, "address", None) or res
        print("播放地址:", url)

    except Exception as e:
        print("获取播放地址失败:", e)


if __name__ == "__main__":
    main()
