import json

import pandas as pd

class FewShotPosts:
    def __init__(self, file_path="dataset/preP.json"):
        self.df=None
        self.unique_tags=None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path,encoding="utf-8") as f:
            posts = json.load(f)
            df=pd.json_normalize(posts)
            df["length"]=df["line_count"].apply(self.category_length)
            # Extract unique tags from all posts
            all_tags = []
            for tag_list in df['tags']:
                if isinstance(tag_list, list):
                    all_tags.extend(tag_list)
            self.unique_tags = sorted(list(set(all_tags)))
            self.df=df

    def category_length(self,line_count):
        if line_count<15:
            return "Short"
        elif line_count<=35:
            return "Medium"
        else:
            return "Long"
    
    def get_tags(self):
        """Return list of unique tags"""
        return self.unique_tags if self.unique_tags is not None else []
    
    def get_filtered_posts(self, length, language, tag):
        """Filter posts by length, language, and tag"""
        if self.df is None:
            return []
        
        # Filter by length and language
        filtered = self.df[
            (self.df['length'] == length) & 
            (self.df['language'] == language)
        ]
        
        # Filter by tag (check if tag is in the tags list)
        result = []
        for idx, row in filtered.iterrows():
            if isinstance(row['tags'], list) and tag in row['tags']:
                result.append({
                    'text': row['text'],
                    'tags': row['tags'],
                    'language': row['language'],
                    'length': row['length']
                })
        
        return result

if __name__=="__main__":
    fs=fewShotPosts()
    pass
