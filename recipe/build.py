#!/usr/bin/env python3

import argparse
import os
import platform
import subprocess
import sys



def run(*args: str) -> None:
    subprocess.run(args, check=True)


def main() -> int:
    parser = argparse.ArgumentParser()

    parser.add_argument("--config",
                        choices=["Debug", "Release"],
                        default="Release")

    args = parser.parse_args()

    src_dir = os.environ["SRC_DIR"]
    build_dir = os.path.join(src_dir, "build")

    if platform.system() == "Windows":
        install_prefix = os.environ["LIBRARY_PREFIX"]
    else:
        install_prefix = os.environ["PREFIX"]

    run(
        "cmake",
        "-S", src_dir,
        "-B", build_dir,
        "-G", "Ninja",
        f"-DCMAKE_BUILD_TYPE={args.config}",
        f"-DCMAKE_INSTALL_PREFIX={install_prefix}"
    )

    run(
        "cmake",
        "--build",
        build_dir
    )

    run(
        "cmake",
        "--install",
        build_dir
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
