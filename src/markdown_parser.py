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
# markdown_parser MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import markdown
import yaml


# --------------------------------------------------
# markdown parser
# --------------------------------------------------
class MarkdownParser:
    @staticmethod
    def parse(text):
        metadata = {}
        content = text

        if text.startswith("---"):
            _, fm, content = text.split("---", 2)
            metadata = yaml.safe_load(fm) or {}
        
        html = markdown.markdown(content)
        return metadata, html
