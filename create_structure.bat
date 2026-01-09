@echo off

REM Root directory
@REM set ROOT=static_site_generator
set ROOT=.

REM Create directories if they do not exist
if not exist "%ROOT%" mkdir "%ROOT%"
if not exist "%ROOT%\bin" mkdir "%ROOT%\bin"
if not exist "%ROOT%\config" mkdir "%ROOT%\config"
if not exist "%ROOT%\content" mkdir "%ROOT%\content"
if not exist "%ROOT%\content\blog" mkdir "%ROOT%\content\blog"
if not exist "%ROOT%\logs" mkdir "%ROOT%\logs"
if not exist "%ROOT%\templates" mkdir "%ROOT%\templates"
if not exist "%ROOT%\templates\partials" mkdir "%ROOT%\templates\partials"
if not exist "%ROOT%\assets" mkdir "%ROOT%\assets"
if not exist "%ROOT%\assets\css" mkdir "%ROOT%\assets\css"
if not exist "%ROOT%\assets\js" mkdir "%ROOT%\assets\js"
if not exist "%ROOT%\assets\images" mkdir "%ROOT%\assets\images"
if not exist "%ROOT%\output" mkdir "%ROOT%\output"
if not exist "%ROOT%\output\blog" mkdir "%ROOT%\output\blog"
if not exist "%ROOT%\src" mkdir "%ROOT%\src"
if not exist "%ROOT%\tests" mkdir "%ROOT%\tests"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\bin\ssg.py"

call :create_py_file "%ROOT%\config\config.py"

call :create_py_file "%ROOT%\src\__init__.py"
call :create_py_file "%ROOT%\src\file_scanner.py"
call :create_py_file "%ROOT%\src\markdown_parser.py"
call :create_py_file "%ROOT%\src\template_renderer.py"
call :create_py_file "%ROOT%\src\site_builder.py"
call :create_py_file "%ROOT%\src\asset_manager.py"
call :create_py_file "%ROOT%\src\utils.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\test_file_scanner.py"
call :create_py_file "%ROOT%\tests\test_markdown_parser.py"
call :create_py_file "%ROOT%\tests\test_template_renderer.py"
call :create_py_file "%ROOT%\tests\test_site_builder.py"
call :create_py_file "%ROOT%\tests\test_asset_manager.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\logs\ssg.log"

call :create_file "%ROOT%\output\index.html"
call :create_file "%ROOT%\output\about.html"
call :create_file "%ROOT%\output\blog\first_post.html"

call :create_file "%ROOT%\assets\css\style.css"
call :create_file "%ROOT%\assets\js\main.js"
call :create_file "%ROOT%\assets\images\logo.png"

call :create_file "%ROOT%\templates\base.html"
call :create_file "%ROOT%\templates\page.html"
call :create_file "%ROOT%\templates\post.html"
call :create_file "%ROOT%\templates\partials\header.html"
call :create_file "%ROOT%\templates\partials\footer.html"

call :create_file "%ROOT%\content\index.md"
call :create_file "%ROOT%\content\about.md"
call :create_file "%ROOT%\content\blog\first_post.md"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
setlocal EnableExtensions EnableDelayedExpansion

set FILEPATH=%~1
set FILENAME=%~n1

REM Skip if already exists
if exist "%FILEPATH%" (
    endlocal
    exit /b 0
)

REM Dry-run support
if "%DRY_RUN%"=="1" (
    echo [DRY-RUN] create python file "%FILEPATH%"
    endlocal
    exit /b
)

REM Write file (redirection must be on opening line)
> "%FILEPATH%" (
echo # --------------------------------------------------
echo # -*- coding: utf-8 -*-
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Static Site Generator Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Static Site Generator - Convert markdown to static HTML pages ^(like Jekyll/ Pelican^)
echo #                   Skills: templating, file traversal, markdown parsing
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
)

REM Error handling
if errorlevel 1 (
    echo [ERROR] Failed to create file: %FILEPATH% 1>&2
    endlocal
    exit /b 1
)

endlocal
exit /b 0