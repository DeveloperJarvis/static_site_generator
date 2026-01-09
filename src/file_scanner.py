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
# file_scanner MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# --------------------------------------------------
# file scanner
# --------------------------------------------------
class FileScanner:
    @staticmethod
    def scan_markdown_files(root):
        md_files = []
        for dirpath, _, filenames in os.walk(root):
            for file in filenames:
                if file.endswith(".md"):
                    md_files.append(os.path.join(dirpath, file))
        return md_files
