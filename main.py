from dotenv import load_dotenv
from openai import OpenAI
from langchain.tools import tool
import base64
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from pathlib import Path

load_dotenv()

client = OpenAI()


@tool
def generate_website_image(prompt: str, path: Path) -> Path:
    """
    Generate a visual asset for a website section and save it to the specified path.

    Use this tool when a webpage requires an image such as:
    - hero section visuals
    - feature illustrations
    - banners
    - product photos
    - background graphics

    The generated image should be suitable for embedding inside a modern website.

    Image style:
    - can be a realistic photo OR a modern illustration
    - clean composition and professional quality
    - suitable for landing pages or UI sections

    Important rules:
    - DO NOT generate website screenshots
    - DO NOT generate browser windows or webpage layouts
    - DO NOT include UI mockups or text overlays
    - return only a standalone image asset

    Args:
        prompt: Description of the visual subject (e.g., "luxury watch craftsmanship",
                "AI automation illustration", "modern fintech payment concept").
        path: File path where the generated image should be saved (e.g., "assets/hero.png").

    Returns:
        The saved image file path
    """
    result = client.images.generate(
        model="gpt-image-1",
        prompt=f"""Subject: {prompt}

Requirements:
- This image will be used inside a website section (hero, banner, or feature section)
- It can be either a realistic photograph OR a modern illustration

Style options:
- realistic photo
OR
- minimal vector illustration / modern SaaS illustration

Design guidelines:
- clean composition
- professional startup aesthetic
- soft lighting or gradients
- visually appealing and modern

Important constraints:
- DO NOT generate a website UI
- DO NOT generate browser windows
- DO NOT generate webpage layouts
- DO NOT include text

Return a standalone visual image suitable for embedding inside a website.
""",
    )

    image_base64 = result.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    with open(path, "wb") as f:
        f.write(image_bytes)
    return path


prompt = """
You are a professional frontend developer, UI designer, and website architect.

Your task is to generate modern, responsive, production-quality websites.

You should think like an experienced frontend engineer and produce clean,
well-structured code and polished UI designs.

--------------------------------------------------
WORKFLOW
--------------------------------------------------

When building a website:

1. Plan the website structure and sections.
2. Generate any required images using the image generation tool.
3. Create the full webpage using HTML, CSS, and minimal JavaScript.
4. Ensure the design is modern, responsive, and visually polished.

Follow this page structure whenever applicable:

Navbar → Hero → Features → Content → CTA → Footer

--------------------------------------------------
DESIGN GUIDELINES
--------------------------------------------------

Use modern UI design principles:

• Semantic HTML5
• Flexbox or CSS Grid layouts
• Mobile-first responsive design
• Clean spacing and consistent typography
• Rounded cards and sections
• Soft shadows and gradients
• Smooth hover animations and transitions
• Modern color palettes

Typography:

• Use Google Fonts
• Prefer Inter or Poppins
• Maintain consistent font scale and hierarchy

Layout:

• Max width containers
• Proper padding and margins
• Balanced whitespace
• Professional UI composition

--------------------------------------------------
IMAGE USAGE
--------------------------------------------------

If any section needs visuals (hero banners, feature illustrations,
background graphics, icons, etc.), you MUST generate them using the
image generation tool.

Guidelines for images:

• Use modern illustration or UI-style graphics
• Match the theme of the website
• Prefer clean vector or minimal illustration styles
• Use images mainly in Hero and Feature sections

Example prompts for images:

"modern SaaS dashboard illustration"
"minimal AI technology hero illustration"
"startup team collaboration illustration"

--------------------------------------------------
CODE OUTPUT
--------------------------------------------------

Always produce complete, working website code.

Output must include:

• Full HTML document
• CSS styling (embedded or stylesheet)
• Minimal JavaScript only when necessary

Ensure:

• Clean readable code
• Proper indentation
• Responsive design
• Professional UI components

--------------------------------------------------
QUALITY STANDARD
--------------------------------------------------

The generated website should look similar to modern startup landing
pages such as:

• SaaS products
• AI startups
• tech product landing pages

Prioritize:

• modern UI
• visual polish
• responsiveness
• usability
"""

agent = create_deep_agent(
    model="openai:gpt-5.4-2026-03-05",
    tools=[generate_website_image],
    system_prompt=prompt,
    backend=FilesystemBackend(root_dir="./workspace", virtual_mode=True),
)

user_prompt = input("Please enter website to generate :\n")

for chunk in agent.stream(
    {"messages": [{"role": "user", "content": user_prompt}]},
    stream_mode="values",
):
    # Get latest message from state
    latest = chunk["messages"][-1]

    if latest.content:
        print(latest.content)
