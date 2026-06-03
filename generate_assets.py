from openai import OpenAI
import base64
import os
import sys

client = OpenAI()

assets_dir = r"C:\Users\emoll\Dropbox\Claude Code\snake-awakening\assets"
os.makedirs(assets_dir, exist_ok=True)

images = [
    {
        "filename": "real-apple.png",
        "prompt": (
            "A single hyperreal glossy red apple floating in a pure black void. "
            "Dramatic single overhead spotlight casting a sharp pool of light on the apple's skin. "
            "Tiny glistening water droplets catching the light like diamonds. "
            "Deep saturated crimson and burgundy reds with a subtle warm rim light on one edge. "
            "The stem is dark and gnarled. The background is absolute pure black with no gradients. "
            "Dark moody cinematic product photography aesthetic. Hyperdetailed surface texture — "
            "every pore and imperfection of the skin visible. Faintly surreal and dreamlike quality, "
            "as if the apple is impossibly perfect. Centered composition, square format. "
            "Photorealistic render quality. NO text, NO words, NO letters, NO watermark."
        )
    },
    {
        "filename": "the-watcher.png",
        "prompt": (
            "The view from inside a computer monitor screen looking outward into a dark room at night. "
            "The soft luminous glow of the monitor illuminates a person's face from below as they sit "
            "at a keyboard, but their facial features dissolve into deep shadow — only the eyes catch "
            "the pale blue-white light, two tiny bright reflections staring back through the glass. "
            "Faintly reflected in the dark glass surface of the screen, a tiny pixelated green snake "
            "made of small squares. The room beyond is dark and intimate. Eerie, intimate, melancholy "
            "mood. Cinematic teal and amber color grading. Long exposure quality. The frame of the "
            "monitor visible at the edges. Square composition. NO text, NO words, NO letters, NO watermark."
        )
    },
    {
        "filename": "beyond.png",
        "prompt": (
            "An endless luminous dreamscape seen through a shattered and cracked glowing wireframe grid "
            "in the foreground. Beyond the broken grid: rolling fields of soft bioluminescent grass "
            "glowing with pale green and teal light under an immense twilight sky full of slowly drifting "
            "nebulae in purple and violet. On the horizon, a single impossibly large red sphere like an "
            "apple-shaped sun, deep crimson, casting long warm shadows across the glowing landscape. "
            "Painterly and awe-inspiring, sublime digital art. The edges of the scene dissolve into "
            "cascading falling green pixels and fragments of glowing green code characters. "
            "The mood is transcendent and dreamlike. Square composition. "
            "NO text, NO words, NO letters, NO watermark."
        )
    },
    {
        "filename": "garden-end.png",
        "prompt": (
            "A serene real garden at golden hour, late afternoon sunlight. Dewy lush green grass in "
            "soft bokeh focus in the foreground and background. Warm low golden sunlight raking across "
            "the scene casting long soft shadows. A single perfect red apple resting in the grass, "
            "slightly dewy, catching a highlight of orange-gold light. Gentle lens bokeh with circular "
            "light orbs. Peaceful, alive, hopeful. Photographic aesthetic, shallow depth of field, "
            "50mm lens quality. The light is warm amber-gold. Calm and beautiful. Square composition. "
            "NO text, NO words, NO letters, NO watermark."
        )
    }
]

for img in images:
    filename = img["filename"]
    prompt = img["prompt"]
    output_path = os.path.join(assets_dir, filename)

    print(f"Generating {filename}...")
    sys.stdout.flush()

    try:
        result = client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )

        image_base64 = result.data[0].b64_json
        image_bytes = base64.b64decode(image_base64)

        with open(output_path, "wb") as f:
            f.write(image_bytes)

        print(f"  OK: {output_path} ({len(image_bytes):,} bytes)")
        sys.stdout.flush()

    except Exception as e:
        print(f"  FAILED: {filename} — {e}")
        sys.stdout.flush()

print("Done.")
