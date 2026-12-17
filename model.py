
import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

load_dotenv()

OUTPUT_DIR = Path("generated")
OUTPUT_DIR.mkdir(exist_ok=True)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5,
    max_retries=2
)


def genrate_content(topic: str, slide_count: int) -> dict:

    prompt = f'''
Create a professional PowerPoint presentation.

Topic: {topic}
Number of slides: {slide_count}

Return ONLY valid JSON in this format:
{{
    "title": "Presentation title",
    "slides": [
        {{
            "title": "Slide heading",
            "bullets": [
                "Short and useful point",
                "Another useful point"
            ]
        }}
    ]
}}

Requirements:
- Return exactly {slide_count} slides.
- Give every slide a clear title.
- Use 3 to 5 concise bullet points per slide.
- Include an introduction and conclusion.
- Avoid repetitive content.
- Use factual, professional language.
- Every slide must have a bullets list.
- Do not use Markdown code fences.
'''

    response = llm.invoke([
        SystemMessage(
            content=(
                "You are an AI presentation content generator. "
                "Create clear and accurate presentation content. "
                "Return valid JSON only."
            )
        ),
        HumanMessage(content=prompt)
    ])

    raw = response.content

    if not isinstance(raw, str):
        raise ValueError("AI returned an invalid response format.")

    raw = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        raw.strip(),
        flags=re.IGNORECASE
    )

    data = json.loads(raw)

    if not isinstance(data, dict):
        raise ValueError("Invalid presentation format.")

    if not isinstance(data.get("title"), str):
        raise ValueError("Presentation title is invalid.")

    slides = data.get("slides")

    if not isinstance(slides, list) or len(slides) != slide_count:
        raise ValueError(
            f"AI must generate exactly {slide_count} slides."
        )

    for index, slide in enumerate(slides):

        if not isinstance(slide, dict):
            raise ValueError(
                f"Slide {index + 1} must be a JSON object."
            )

        if not isinstance(slide.get("title"), str):
            raise ValueError(
                f"Slide {index + 1} has an invalid title."
            )

        # Correct key: bullets, not bullet
        bullets = slide.get("bullets")

        if isinstance(bullets, str):
            bullets = [bullets]

        if not isinstance(bullets, list):
            raise ValueError(
                f"Slide {index + 1} has invalid bullet points."
            )

        bullets = [
            bullet.strip()
            for bullet in bullets
            if isinstance(bullet, str) and bullet.strip()
        ]

        if not bullets:
            raise ValueError(
                f"Slide {index + 1} has no valid bullet points."
            )

        slide["bullets"] = bullets

    return data


def create_ppt(data: dict) -> Path:

    prs = Presentation()

    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # Title slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])

    slide.shapes.title.text = data["title"]
    slide.placeholders[1].text = "saroj.ai"

    for paragraph in slide.shapes.title.text_frame.paragraphs:
        paragraph.font.size = Pt(34)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(31, 78, 121)

    # Content slides
    for item in data["slides"]:

        slide = prs.slides.add_slide(prs.slide_layouts[6])

        # Slide heading
        title_box = slide.shapes.add_textbox(
            Inches(0.7), Inches(0.45),
            Inches(11.9), Inches(0.8)
        )

        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        title_frame.text = item["title"]

        for paragraph in title_frame.paragraphs:
            paragraph.font.size = Pt(28)
            paragraph.font.bold = True
            paragraph.font.color.rgb = RGBColor(31, 78, 121)

        # Bullet points
        body = slide.shapes.add_textbox(
            Inches(1), Inches(1.7),
            Inches(11.2), Inches(4.9)
        )

        frame = body.text_frame
        frame.word_wrap = True

        for index, bullet in enumerate(item["bullets"]):

            paragraph = (
                frame.paragraphs[0]
                if index == 0
                else frame.add_paragraph()
            )

            paragraph.text = bullet
            paragraph.level = 0
            paragraph.font.size = Pt(20)
            paragraph.space_after = Pt(15)

        # Slide number
        footer = slide.shapes.add_textbox(
            Inches(11.8), Inches(7.0),
            Inches(0.8), Inches(0.25)
        )

        footer.text_frame.text = str(len(prs.slides))

        for paragraph in footer.text_frame.paragraphs:
            paragraph.alignment = PP_ALIGN.RIGHT
            paragraph.font.size = Pt(10)

    # Save presentation after all slides are created
    safe_title = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        data["title"]
    ).strip("_")[:50] or "presentation"

    output_path = OUTPUT_DIR / f"{safe_title}.pptx"

    prs.save(str(output_path))

    return output_path


def generate_presentation(topic: str, slide_count: int) -> Path:

    data = genrate_content(topic, slide_count)

    return create_ppt(data)
