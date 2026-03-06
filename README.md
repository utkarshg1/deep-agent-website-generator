# AI Website Generator

An AI-powered tool that generates **modern, responsive landing pages** with **automatically created visual assets**.

The system uses a **Deep Agent architecture** powered by **OpenAI models**, capable of planning a website, generating images for sections, and producing complete production-ready HTML/CSS.

The generated output includes:

* Clean semantic HTML
* Modern responsive layouts
* Professional UI styling
* Automatically generated illustrations
* Website-ready image assets

---

# Features

### AI Website Generation

Provide a simple prompt such as:

```
AI SaaS product for automating customer support
```

The agent will generate:

* Website structure
* Responsive layout
* UI components
* Visual assets

---

### Automatic Image Generation

The agent generates images for sections like:

* Hero banners
* Feature illustrations
* Product visuals
* Background graphics

Images are generated using **OpenAI's image model** and stored in the workspace.

---

### Modern UI Design

Generated websites follow modern frontend design practices:

* Semantic HTML5
* Flexbox / CSS Grid
* Mobile-first responsiveness
* Smooth animations
* Clean spacing
* Soft shadows and gradients
* Professional typography

Fonts are loaded from **Google Fonts** (Inter / Poppins).

---

### Deep Agent Architecture

The system uses **DeepAgents** to:

1. Plan the website structure
2. Generate required visual assets
3. Assemble a complete webpage
4. Save files into a workspace filesystem

---

# Project Structure

```
project/
│
├── main.py
├── .env
├── workspace/
│   ├── assets/
│   │   └── hero.png
│   └── index.html
│
└── README.md
```

Generated websites and images are saved inside the **workspace directory**.

---

# Installation

### 1. Clone the repository

```
git clone https://github.com/utkarshg1/deep-agent-website-generator.git
cd deep-agent-website-generator
```

---

### 2. Install dependencies

Using pip:

```
pip install openai python-dotenv langchain deepagents
```

or using **uv**:

```
uv sync
```

---

### 3. Configure Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_api_key
```

---

# Usage

Run the application:

```
python main.py
```

Enter a prompt describing the website:

```
Please enter website to generate :
AI startup that helps companies automate document processing
```

The agent will:

1. Plan the website
2. Generate images
3. Build the webpage
4. Save output files

---

# Example Prompts

```
AI SaaS platform for marketing analytics
Fintech startup landing page
Crypto trading platform
AI healthcare assistant product
Startup for remote team collaboration
```

---

# Generated Website Sections

Typical structure produced:

```
Navbar
Hero Section
Features Section
Content Section
Call To Action
Footer
```

---

# Image Generation Tool

The agent includes a custom tool:

```
generate_website_image(prompt: str, path: Path)
```

It:

* Generates images using OpenAI
* Saves them locally
* Returns the file path for use in HTML

Images are designed to fit:

* hero sections
* feature blocks
* banners
* landing page visuals

---

# Technologies Used

* **Python**
* **OpenAI API**
* **DeepAgents**
* **LangChain Tools**
* **HTML5 / CSS3**
* **Google Fonts**

---

# Example Output

Generated website includes:

* Responsive layout
* Modern startup design
* AI-generated illustrations
* Clean semantic HTML
* Production-ready UI

---

# Future Improvements

Potential enhancements:

* Multi-page website generation
* React / Next.js output
* Tailwind CSS support
* Component libraries
* Automatic SEO tags
* Image optimization
* Deployment integration

---