## **Low-Level Design (LLD) for Static Site Generator**

### **Overview**

The **Static Site Generator** (SSG) converts **Markdown** files into static **HTML** pages. This is similar to popular static site generators like **Jekyll** or **Pelican**. The tool will traverse directories, parse markdown files, apply templates, and output HTML pages. The architecture is modular, allowing for easy extensions like adding custom templating engines or extending Markdown features.

---

### **Key Components**

1. **Input Handler**

   - **Objective**: Read and parse input files (Markdown).
   - **Details**: This component will read markdown files from specified directories. It will:

     - Traverse directories recursively to find all `.md` files.
     - Read each markdown file for content.

2. **Markdown Parser**

   - **Objective**: Convert Markdown to HTML.
   - **Details**: This component will leverage a Markdown parser (such as **Python-Markdown**) to convert `.md` files into HTML:

     - Parse markdown syntax (headers, paragraphs, lists, images, links, etc.).
     - Optionally extend with custom markdown plugins (e.g., custom syntax or enhanced HTML features).

3. **Template Engine**

   - **Objective**: Apply HTML templates to the parsed content.
   - **Details**: The generator should use a templating engine to create the final HTML pages from parsed Markdown:

     - The template engine can be **Jinja2** (or any other templating engine) to separate content from layout.
     - Templates will have placeholders for content, title, metadata, and any other dynamic variables.

4. **File System Manager**

   - **Objective**: Manage output files and directories.
   - **Details**: The component handles file output, such as creating the appropriate directories for each generated HTML page and saving the result:

     - Organize HTML pages in the same directory structure as the input Markdown files.
     - Copy static assets (CSS, JS, images) into the output directory.

5. **Metadata Extractor**

   - **Objective**: Extract metadata from Markdown files (front matter).
   - **Details**: Some static site generators use "front matter" (YAML or TOML) to define page metadata:

     - The metadata can define page titles, author information, categories, or tags.
     - The metadata extractor will read and process this information and pass it to the template engine.
     - If no metadata exists, default values (like page title) will be used.

6. **Assets Copier**

   - **Objective**: Copy static assets (CSS, images, JavaScript, etc.) to the output folder.
   - **Details**: This component will ensure that static resources like stylesheets, JavaScript, and images are copied from the input project folder to the output folder.

     - Maintain the directory structure for assets.
     - Optionally minify or optimize assets (e.g., CSS and JavaScript).

7. **Site Generator**

   - **Objective**: Orchestrate the entire static site generation process.
   - **Details**: This component will tie all components together:

     - It will call the **Markdown Parser** for each markdown file.
     - Apply the **Template Engine** to the parsed content.
     - Write the output to the appropriate HTML file using the **File System Manager**.
     - Handle any command-line options (e.g., specifying the input/output directory).

8. **CLI (Command-Line Interface)**

   - **Objective**: Provide a simple interface for users to interact with the static site generator.
   - **Details**: The CLI will allow users to specify:

     - Input directories containing Markdown files.
     - Output directories for HTML files and static assets.
     - Options for custom templates or additional configurations.
     - Example CLI: `python ssg.py generate --input content/ --output site/`

---

### **Component Details**

1. **Input Handler**

   - **Input**: Directory path or list of Markdown files.
   - **Output**: List of file paths to Markdown files.
   - **Tasks**:

     - Traverse directories.
     - Identify Markdown files (e.g., `.md`).
     - Return a list of Markdown file paths.

   - **Libraries/Tools**: `os`, `glob`

2. **Markdown Parser**

   - **Input**: Markdown text (from files).
   - **Output**: HTML string.
   - **Tasks**:

     - Parse Markdown syntax into HTML.
     - Extend Markdown syntax if necessary (e.g., custom block elements).

   - **Libraries/Tools**: `python-markdown`, `Mistune`, `Markdown-it-py`

3. **Template Engine**

   - **Input**: HTML content, metadata, layout templates.
   - **Output**: Final HTML pages.
   - **Tasks**:

     - Load templates (header, footer, layout).
     - Insert dynamic content into templates (using Jinja2 syntax).
     - Apply front matter metadata (title, description) to templates.

   - **Libraries/Tools**: `Jinja2`

4. **File System Manager**

   - **Input**: Output directory path, file paths for generated HTML files.
   - **Output**: HTML files written to disk.
   - **Tasks**:

     - Create output directory structure.
     - Write HTML files to disk.
     - Handle any file overwriting issues or conflicts.

   - **Libraries/Tools**: `os`, `shutil`

5. **Metadata Extractor**

   - **Input**: Markdown content with front matter (YAML, TOML, or JSON).
   - **Output**: Dictionary or object containing metadata.
   - **Tasks**:

     - Parse front matter (YAML, TOML, JSON).
     - Extract metadata like title, tags, description, etc.

   - **Libraries/Tools**: `PyYAML`, `toml`, `json`, `frontmatter`

6. **Assets Copier**

   - **Input**: List of assets (CSS, JS, images).
   - **Output**: Copied assets in the output directory.
   - **Tasks**:

     - Copy assets into the output directory, preserving the directory structure.
     - Optionally minify assets.

   - **Libraries/Tools**: `shutil`, `os`, `cssmin`, `jsmin`

7. **Site Generator**

   - **Input**: Input files, output directory.
   - **Output**: Static HTML site with assets.
   - **Tasks**:

     - Call the **Input Handler** to get Markdown files.
     - Parse each file with the **Markdown Parser**.
     - Apply templates using the **Template Engine**.
     - Copy static assets via the **Assets Copier**.
     - Generate a final **HTML output** in the **output directory**.

   - **Libraries/Tools**: Custom orchestration of the modules above.

8. **CLI**

   - **Input**: Command-line arguments for input and output directories.
   - **Output**: Command execution with feedback and success message.
   - **Tasks**:

     - Parse command-line arguments.
     - Validate input/output paths.
     - Call the **Site Generator**.

   - **Libraries/Tools**: `argparse`

---

### **High-Level Flow**

1. **Input Handling**

   - User specifies the input directory containing Markdown files.
   - The Input Handler traverses the directory and returns a list of `.md` files.

2. **Markdown Parsing**

   - Each markdown file is processed by the Markdown Parser to convert it to HTML.
   - Any front matter (metadata) is extracted using the Metadata Extractor.

3. **Template Application**

   - The Template Engine applies the layout template (header, footer, etc.) to each parsed Markdown file.
   - The metadata (e.g., title, description) is injected into the template.

4. **File Writing**

   - The output HTML is written to the specified output directory.
   - If necessary, a directory structure is created to mirror the input Markdown file structure.

5. **Static Assets**

   - Static assets like CSS, JS, and images are copied from the input directory to the output directory.
   - The Assets Copier handles the copying and optionally optimizes assets.

6. **Final Output**

   - After processing all markdown files and copying static assets, the final static website is ready for viewing.

---

### **Technologies and Libraries**

1. **Markdown Parsing**

   - `python-markdown`
   - `Mistune`
   - `Markdown-it-py`

2. **Template Engine**

   - `Jinja2`

3. **File System Management**

   - `os`, `shutil`

4. **Front Matter Parsing**

   - `PyYAML`
   - `toml`
   - `frontmatter`

5. **Asset Management**

   - `shutil`, `os`
   - `cssmin`, `jsmin` (optional for minification)

6. **CLI**

   - `argparse`

---

### **Design Considerations**

1. **Efficiency & Scalability**

   - **Streaming processing**: Handle large files efficiently without loading everything into memory.
   - **Directory traversal**: Ensure directory traversal works recursively and efficiently.

2. **Modularity**

   - Loose coupling between components ensures that the system can be easily extended or modified (e.g., adding new parsers or template engines).

3. **Customizability**

   - Allow custom templates and static asset handling via configuration files or command-line arguments.

4. **Error Handling**

   - Proper error handling for file I/O, Markdown parsing, and template rendering errors.
   - Graceful fallback for missing front matter or template variables.

5. **Testing**

   - Ensure unit tests for individual components like Markdown parsing, template rendering,

file I/O, etc.

- Integration tests to verify the complete flow from Markdown to HTML generation.

---

### **Conclusion**

The **Static Site Generator** is a highly modular system that reads Markdown files, processes them through a Markdown parser and template engine, and outputs static HTML pages. The design ensures flexibility, extensibility, and scalability, making it an ideal tool for generating static websites in Python.
