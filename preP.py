import json
from importlib.metadata import metadata
from tempfile import template

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from llm_file import llm


def process_posts(rawdata_file_path, processed_data_file_path:None):
    extended_posts = []
    with open(rawdata_file_path, encoding='utf-8') as rawdata_file:
        posts = json.load(rawdata_file)

        for post in posts:
            metadata=extract_data(post['text'])
            post_with_details = {**post, **metadata}
            extended_posts.append(post_with_details)
            # post={'text':'abc','engagement':110}
            # metadata={'line_count':15,'language':'English','tags':['AI Productivity Tools','Career Development']}
    # for eachPost in extended_posts:
    #     print(eachPost)

    unified_tags=get_unified_tags(extended_posts)
    for post in extended_posts:
        current_tags=post['tags']
        new_tags={unified_tags[tag] for tag in current_tags}
        post['tags']=list(new_tags)

    with open(processed_data_file_path, encoding='utf-8',mode="w") as outfile:
        json.dump(extended_posts, outfile, indent=4)

def get_unified_tags(extended_posts):
    # this function is used to collectively define the tags
    uniqu_tags=set()
    for post in extended_posts:
        uniqu_tags.update(post['tags'])

    uniqu_tags_list=','.join(uniqu_tags)

    template='''I will give you a list of tags. You need to unify tags with the following requirements,

    1. Tags are unified and merged to create a shorter list.
        Example 1: "Jobseekers", "Job Hunting" can be all merged into a single tag "Job Search".
        Example 2: "Motivation", "Inspiration", "Drive" can be mapped to "Motivation"
        Example 3: "Personal Growth", "Personal Development", "Self Improvement" can be mapped to "Self Impro
        Example 4: "Scam Alert", "Job Scam" etc. can be mapped to "Scams"
    2. Each tag should be follow title case convention. example: "Motivation", "Job Search"
    3. Output should be a JSON object, No preamble
    3. Output should have mapping of original tag and the unified tag.
    For example: {{"Jobseekers": "Job Search", "Job Hunting": "Job Search", "Motivation": "Motivation}}
    here is the list of tags:
    {tags}
    '''

    promptT = PromptTemplate.from_template(template)
    chain = promptT | llm
    response = chain.invoke(input={'tags': str(uniqu_tags_list)})
    try:
        json_parser = JsonOutputParser()
        res = json_parser.parse(response.content)
    except OutputParserException:
        raise OutputParserException("context too big.Unable to parse context.")
    return res

def extract_data(post):
    template='''
    You are given a LinkedIn post.You need to Extract the number of lines,language of the post and tags.
    
    1.Return a valid JSON.no preamble.
    2.The JSON object should have exactly three keys: line_count, language and tags 
    3.tags in an array of text tags. Extract a maximum of two tags. 
    4.The language should be either "English" or "Hinglish (English+Hindi).

    Here is the actual post on which you need to perform  task:
    {Post}
    '''
    promptT=PromptTemplate.from_template(template)
    chain= promptT | llm
    response=chain.invoke(input={'Post': post})
    try:
        json_parser=JsonOutputParser()
        metadata=json_parser.parse(response.content)
        return metadata
    except OutputParserException:
        raise OutputParserException("context too big.Unable to parse context.")



if __name__=="__main__":
    process_posts("dataset/rawdata.json","dataset/preP.json")