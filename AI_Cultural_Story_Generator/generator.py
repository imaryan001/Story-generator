import random

class StoryGenerator:
    def __init__(self):
        self.intros = [
            "Once upon a time in {region},",
            "In the heart of {region},",
            "Long ago, in the ancient lands of {region},",
            "In a forgotten corner of {region},"
        ]

        self.middles = [
            "the people whispered tales of {title}, a legend that shaped generations.",
            "there lived a soul destined to uncover the forgotten truth of {title}.",
            "a brave heart stepped into a journey that would change fate itself — the secret of {title}.",
            "the festival lights glowed brighter each year, reminding everyone of {title}."
        ]

        self.special_stories = {
            "diwali": "Diwali was approaching, and the streets of {region} glowed with a million diyas. Families gathered, sweets filled homes, and chants of joy echoed everywhere. It was said that on this night, Lord Rama returned from exile, and the light of goodness defeated darkness forever.",
            "holi": "Holi brought colors to the winds of {region}. Children danced, colors flew, drums echoed, and laughter filled every heart. The tale of Krishna and Radha made the celebration magical — colors becoming symbols of eternal love.",
            "dussehra": "The festival of Dussehra marked the triumph of good over evil. In {region}, huge effigies of Ravana stood tall, only to be burned by flaming arrows. The sky glowed with victory, and the world remembered that evil may rise — but never wins.",
            "ram navami": "On Ram Navami, the temples of {region} shimmered with prayers and songs. Devotees celebrated the birth of Lord Rama, the embodiment of truth, courage and virtue. Flowers, music and devotion filled every soul with peace."
        }

        self.endings = [
            "And thus, the legacy of {title} lived forever.",
            "Peace returned to {region}, and hope lit the world once more.",
            "Their courage ensured that the tale of {title} would never fade.",
            "From that day forward, the world remembered what {title} truly meant."
        ]

    def generate(self, title, region, tone, length, keywords):
        title_lower = title.lower()

        intro = random.choice(self.intros).format(region=region)
        middle = random.choice(self.middles).format(title=title)
        ending = random.choice(self.endings).format(title=title, region=region)

        tone_styles = {
            "dark": "The air was heavy, shadows twisted, and secrets whispered in silence.",
            "warm": "Sunlight danced, laughter echoed, and hearts felt lighter than ever.",
            "mystical": "Magic pulsed through the sky, and unseen forces shaped every moment.",
            "adventurous": "Danger lurked at every step, but bravery burned brighter."
        }

        tone_text = tone_styles.get(tone.lower(), "")

        keyword_part = ""
        if keywords:
            keyword_part = f" The story carried the essence of {keywords}, shaping every chapter."

        # 🌟 Special Festival Auto-Stories
        if any(x in title_lower for x in ["diwali", "holi", "dussehra", "ram navami"]):
            for key, val in self.special_stories.items():
                if key in title_lower:
                    long_story = (
                        f"{intro} {tone_text} {val.format(region=region)} "
                        f"Families shared joy, children played, elders prayed, "
                        f"and happiness touched every soul. {keyword_part} "
                        f"People believed that as long as {title} was celebrated, "
                        f"love and goodness would remain. {ending}"
                    )
                    return long_story

        # ✅ Length control
        if length == "long":
            story = (
                f"{intro} {tone_text} {middle} "
                f"For days and nights, the journey continued. Rivers, forests, mountains—nothing stopped the determination. "
                f"Every moment taught courage, every step created destiny. {keyword_part} "
                f"The story grew deeper, the mystery stronger, and hearts braver. "
                f"Finally, {ending}"
            )
        else:
            story = f"{intro} {tone_text} {middle} {ending}"

        return story
