from llm_file import llm
from fewShots import FewShotPosts

few_shot = FewShotPosts()


def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    if length == "Medium":
        return "6 to 10 lines"
    if length == "Long":
        return "11 to 15 lines"


def generate_post(length, language, tag):
    prompt = get_prompt(length, language, tag)
    response = llm.invoke(prompt)
    return response.content


def get_prompt(length, language, tag):
    length_str = get_length_str(length)

    # Enhanced prompt with emoji and formatting requirements
    prompt = f'''
    Generate a professional, engaging LinkedIn post with the following specifications:

    TOPIC: {tag}
    LENGTH: {length_str}
    LANGUAGE: {language}
    
    CRITICAL REQUIREMENTS:
    1. Use relevant emojis strategically throughout the post (5-10 emojis total)
    2. Make it visually appealing with proper spacing and line breaks
    3. Start with a compelling hook (1-2 lines) that grabs attention immediately
    4. Include MULTIPLE key points, tips, or insights (minimum 5-7 points for Medium/Long, 3-4 for Short)
    5. Structure content with clear sections:
       - Opening hook with emoji
       - Main content with multiple bullet points or numbered items (each with relevant emojis)
       - Each point should be valuable and actionable
       - Use emojis to differentiate between points (e.g., 💡 🚀 ⚡ 🎯 📊 💼 🔥)
    6. Include specific examples, statistics, or real-world applications where relevant
    7. End with a strong call-to-action or engaging question that encourages interaction
    8. Make it authentic, conversational, and human - avoid robotic language
    9. Ensure 100% original content - no plagiarism, create fresh perspectives
    10. Use formatting like **bold text** for emphasis on key takeaways
    11. If Language is Hinglish, naturally mix Hindi and English words/phrases
    
    CONTENT STRUCTURE:
    - Hook/Opening (with emoji) → 1-2 lines
    - Main Body → Multiple key points (5-7 for Medium/Long, 3-4 for Short)
      * Each point should be on a new line or clearly separated
      * Use emojis to make each point visually distinct
      * Include actionable advice, insights, or tips
    - Closing → Call-to-action or question (with emoji)
    
    EMOJI GUIDELINES:
    - Use topic-relevant emojis strategically:
      * 💼 Career/Business | 🚀 Growth/Progress | 💡 Ideas/Insights
      * ⚡ Energy/Action | 🎯 Focus/Goals | 📊 Data/Analytics
      * 🔥 Trending/Hot | ✨ Quality/Excellence | 🌟 Success
      * 💪 Strength/Motivation | 🎓 Learning/Education | 🤝 Networking
    - Use emojis to break up text and add visual interest
    - Don't overuse - maintain professionalism
    - Use different emojis for different points to create visual variety
    
    FORMATTING STYLE:
    - Use line breaks between sections for readability
    - Make it scannable - readers should quickly understand key points
    - Use emojis at the start of key points or sections
    - Keep paragraphs short (2-3 lines max)
    - Use spacing to create visual breathing room
    
    The post should be engaging, valuable, shareable, and stand out from generic content. 
    Write ONLY the post content, no preamble, no explanations, no meta-commentary.
    '''

    examples = few_shot.get_filtered_posts(length, language, tag)

    if len(examples) > 0:
        prompt += "\n\nSTYLE REFERENCE - Use similar writing style and engagement techniques from these examples:\n"

    for i, post in enumerate(examples):
        post_text = post['text']
        prompt += f'\n\n--- Example {i+1} ---\n{post_text}\n'

        if i == 1: # Use max two samples
            break
    
    prompt += "\n\nNow generate a fresh, original LinkedIn post following all the above requirements:"

    return prompt


if __name__ == "__main__":
    print(generate_post("Medium", "English", "Mental Health"))