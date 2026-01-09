# --------------------------------------------------
# -*- coding: utf-8 -*-
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Static Site Generator Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Static Site Generator - Convert markdown to static HTML pages (like Jekyll/ Pelican)
#                   Skills: templating, file traversal, markdown parsing
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# ssg MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import sys
import os

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, PROJECT_ROOT)

import argparse
from src.site_builder import SiteBuilder


def main():
    parser = argparse.ArgumentParser(
        description="Static Site Generator"
    )
    parser.add_argument("--input", default="content",
                        help="Content directory")
    parser.add_argument("--output", default="output",
                        help="Output directory")
    parser.add_argument("--templates", default="templates",
                        help="Templates directory")
    parser.add_argument("--assets", default="asstes",
                        help="Assets directory")
    
    args = parser.parse_args()

    builder = SiteBuilder(
        content_dir=args.input,
        output_dir=args.output,
        template_dir=args.templates,
        assets_dir=args.assets,
    )

    builder.build()
    print("✅ Site generated successfully")


if __name__ == "__main__":
    main()
