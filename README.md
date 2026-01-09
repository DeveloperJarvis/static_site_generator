# Static Site Generator

A **Static Site Generator** (SSG) that converts Markdown files to static HTML pages, similar to tools like Jekyll or Pelican. This tool reads Markdown content, applies customizable templates, and outputs static HTML files for a fully functional website.

---

## Features

- **Markdown to HTML Conversion**: Converts `.md` files into clean, static HTML pages.
- **Customizable Templates**: Uses templates (via Jinja2) for creating consistent layouts for all pages.
- **Front Matter Support**: Uses YAML front matter for custom metadata such as page titles, descriptions, and more.
- **Static Asset Handling**: Automatically copies CSS, JavaScript, images, and other static assets to the output directory.
- **Command-line Interface**: A simple command-line interface to run the generator and specify input and output directories.
- **Cross-platform**: Works on Windows, macOS, and Linux.

---

## Installation

### Prerequisites

- **Python 3.x**: This tool is built using Python 3 and requires Python 3.6 or higher.

### Install the dependencies

1. Clone the repository:

   ```bash
   git clone https://github.com/DeveloperJarvis/static-site-generator.git
   cd static-site-generator
   ```

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Command-line Interface (CLI)

You can use the Static Site Generator from the command line to generate your static website from Markdown files.

```bash
python ssg.py generate --input content/ --output site/
```

#### Parameters:

- `--input`: Path to the directory containing Markdown files.
- `--output`: Path to the directory where the generated static site (HTML files) will be saved.

Example:

```bash
python ssg.py generate --input content/ --output site/
```

This will:

- Traverse the `content/` directory to find all Markdown files.
- Process each `.md` file to generate corresponding HTML files.
- Copy all static assets like images and stylesheets into the `site/` directory.

---

## Folder Structure

```
static-site-generator/
│
├── content/                      # Directory containing Markdown files
│   ├── about.md                  # A sample Markdown file
│   ├── blog/                     # Subfolder with more Markdown files
│   │   └── post1.md
│   └── contact.md
│
├── output/                       # Directory where HTML pages will be generated
│   └── about.html                # Generated HTML page from about.md
│   └── blog/
│       └── post1.html
│   └── contact.html
│
├── templates/                    # Templates for HTML generation
│   ├── layout.html               # The main layout template
│   └── header.html               # Header partial
│   └── footer.html               # Footer partial
│
├── assets/                       # Static assets (images, CSS, JS)
│   ├── style.css
│   └── logo.png
│
├── ssg.py                        # Main script to run the static site generator
├── requirements.txt              # Dependencies for the project
├── README.md                     # Project documentation
└── LICENSE                       # License for the project
```

---

## Features Overview

### 1. **Markdown Parsing**

The Markdown files are parsed into HTML using the Python-Markdown library. This allows for the automatic conversion of Markdown content to well-formatted HTML.

### 2. **Template Rendering**

Jinja2 is used as the templating engine to generate the final HTML pages based on the Markdown content. You can define a base `layout.html` template and extend it on individual pages.

### 3. **Front Matter**

The tool supports **YAML front matter** for defining metadata at the top of your Markdown files, such as titles, descriptions, and keywords. This metadata can be used within templates to customize each page's content.

Example of Front Matter in a Markdown file:

```yaml
---
title: "About Us"
description: "Learn more about us"
---
# About Us

We are a small team passionate about building tools.
```

### 4. **Asset Handling**

The tool can automatically handle static assets such as:

- **Images**: Any image referenced in your Markdown content is copied over to the output directory.
- **CSS and JS**: Static files like `style.css` or custom JavaScript files are also copied into the output folder.

### 5. **CLI Interface**

The command-line interface allows users to specify the input and output directories. You can specify the location of your Markdown files, the location of your output folder, and other configuration options directly through the CLI.

---

## Example

Here’s how a typical Markdown file might look:

### `content/about.md`

```yaml
---
title: "About Us"
description: "Learn more about our mission and values."
---
# About Us

Welcome to our website! We are a team of developers dedicated to building great tools for developers.

![Team Photo](assets/team.jpg)
```

This file will be converted into an HTML file, `about.html`, with the following content:

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>About Us</title>
  </head>
  <body>
    <header>
      <!-- Header content -->
    </header>

    <main>
      <h1>About Us</h1>
      <p>
        Welcome to our website! We are a team of developers dedicated to
        building great tools for developers.
      </p>
      <img src="assets/team.jpg" alt="Team Photo" />
    </main>

    <footer>
      <!-- Footer content -->
    </footer>
  </body>
</html>
```

The metadata in the front matter (title, description) can be used within templates to customize the output.

---

## Customization

### **Templates**

- **layout.html**: The main layout template that contains the structure of your pages, including headers, footers, and the main content area.
- **partials**: Reusable components like `header.html` or `footer.html` can be included in your main layout or individual pages.

### **Theming**

You can easily change the look and feel of the site by modifying the CSS files located in the `assets/` folder or adjusting the templates to match your preferred design.

---

## License

This project is licensed under the **GNU General Public License (GPL-3.0)**.

See the `LICENSE` file for more details.

---

## Contributing

Feel free to contribute to this project by forking the repository and submitting pull requests. Bug reports, feature requests, and improvements are always welcome.

---

## Contact

- **Author**: Developer Jarvis (Pen Name)
- **GitHub**: [DeveloperJarvis](https://github.com/DeveloperJarvis)
- **Email**: [developer@example.com](mailto:developer@example.com)
