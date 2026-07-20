import replicate
import os
from dotenv import load_dotenv
import io

# Load .env file
load_dotenv()


def virtual_tryon(person_bytes, cloth_bytes):
    prompt = """A realistic photo of the SAME person wearing the EXACT provided clothing. 
    Do not change gender. Preserve face and body. The t-shirt sleeve should be the same as the cloth's sleeve. 
    Do not change sleeve type. Do not change clothing style."""

    try:
        person_file = io.BytesIO(person_bytes)
        cloth_file = io.BytesIO(cloth_bytes)
        output = replicate.run(
            "cuuupid/idm-vton:0513734a452173b8173e907e3a59d19a36266e55b48528559432bd21c7d7e985",
            input={
                "garment_des": prompt,
                "human_img": person_file,
                "garm_img": cloth_file,
            }
        )

        # return {
        #     "image_url": output[0] if isinstance(output, list) else str(output)
        # }
        return {
            "image_url": output.url
        }

    except Exception as e:
        print("❌ Try-on error:", str(e))
        return None