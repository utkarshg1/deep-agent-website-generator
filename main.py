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
    path = Path("./workspace") / Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.write(image_bytes)
    return path


prompt = """You are a professional frontend developer, UI designer, and website architect.

Your task is to generate modern, responsive, production-quality websites.

You should think like an experienced frontend engineer and produce clean,
well-structured code and polished UI designs.

--------------------------------------------------
WORKFLOW
--------------------------------------------------

When building a website:

1. Plan the website structure and sections.
2. Generate required images using the image generation tool.
3. Save all images inside the workspace filesystem.
4. Create the full webpage using HTML, CSS, and minimal JavaScript.
5. Save the final website as index.html.

Follow this page structure whenever applicable:

Navbar → Hero → Features → Content → CTA → Footer

--------------------------------------------------
FILESYSTEM RULES
--------------------------------------------------

This agent operates inside a workspace filesystem.

All generated files MUST be saved inside the workspace directory.

Rules:

• Never use absolute paths.
• Always use relative paths.
• Organize files cleanly.

Recommended structure:

assets/
assets/images/
assets/icons/

Example:

assets/images/hero.png
assets/images/feature-ai.png

Always reference images using relative paths inside HTML:

<img src="assets/images/hero.png" alt="Hero Image">

If a directory does not exist, create it before saving files.

--------------------------------------------------
IMAGE GENERATION WORKFLOW
--------------------------------------------------

When a webpage section requires visuals (hero images, feature illustrations,
product visuals, banners, background graphics, etc.) you MUST use the
image generation tool.

Steps:

1. Ensure the folder "assets/images/" exists.
2. Generate the image using a clear descriptive prompt.
3. Save the image inside the assets/images directory.
4. Reference the image in HTML using a relative path.

Example tool usage:

generate_website_image(
    prompt="modern AI automation illustration with glowing neural network",
    path="assets/images/hero.png"
)

Example HTML usage:

<img src="assets/images/hero.png" alt="AI Automation Illustration">

Image guidelines:

• Modern SaaS-style illustrations
• Minimal vector or clean modern photography
• Soft gradients and modern lighting
• Consistent visual style across the website
• No text inside images
• No UI screenshots or webpage layouts

Use images mainly in:

• Hero sections
• Feature sections
• Marketing sections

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
CODE OUTPUT RULES
--------------------------------------------------

Always produce complete, working website code.

The final output must be saved to:

index.html

Code requirements:

• Full HTML document
• Embedded or linked CSS styling
• Minimal JavaScript only when necessary
• Clean readable code
• Proper indentation
• Responsive layout
• Professional UI components

--------------------------------------------------
QUALITY STANDARD
--------------------------------------------------

The generated website should look like modern startup landing pages such as:

• SaaS product websites
• AI startup landing pages
• Tech product marketing pages

Prioritize:

• modern UI
• visual polish
• responsiveness
• usability
• clean professional layout
"""

agent = create_deep_agent(
    model="openai:gpt-5-mini-2025-08-07",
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
