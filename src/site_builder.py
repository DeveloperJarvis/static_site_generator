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
# site_builder MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
from src.file_scanner import FileScanner
from src.markdown_parser import MarkdownParser
from src.template_renderer import TemplateRenderer
from src.asset_manager import AssetManager
from src.utils import ensure_dir
from config.config import DEFAULT_TEMPLATE


# --------------------------------------------------
# site builder
# --------------------------------------------------
class SiteBuilder:
    def __init__(self, content_dir, output_dir, template_dir,
                 assets_dir):
        self.content_dir = content_dir
        self.output_dir = output_dir
        self.renderer = TemplateRenderer(template_dir)
        self.assets_dir = assets_dir
    
    def build(self):
        ensure_dir(self.output_dir)
        AssetManager.copy_assets(self.assets_dir,
                                 self.output_dir)

        md_files = FileScanner.scan_markdown_files(
            self.content_dir
        )

        for md_file in md_files:
            self.process_markdown(md_file)
    
    def process_markdown(self, filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
        
        metadata, html = MarkdownParser.parse(text)

        relative_path = os.path.relpath(filepath,
                                        self.content_dir)
        output_path = os.path.splitext(relative_path)[0] + ".html"
        full_output_path = os.path.join(self.output_dir,
                                        output_path)
        
        ensure_dir(os.path.dirname(full_output_path))

        rendered = self.renderer.render(
            metadata.get("template", DEFAULT_TEMPLATE),
            {
                "content": html,
                "meta": metadata,
            },
        )

        with open(full_output_path, "w", encoding="utf-8") as f:
            f.write(rendered)
