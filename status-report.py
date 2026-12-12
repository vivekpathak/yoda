#!/bin/env python3

import subprocess
import sys
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

class StatusReport(object):

    def __init__(self, dirs):
        self.dirs = dirs
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash",
            include_thoughts=True,
            max_tokens=None,
            timeout=30,
            max_retries=2,
            )
        self.setup_message = "You are a helpful assistant that " +\
            "summarizes git commit history into categorized text " +\
            "of maximum length one page"

    def _get_llm_response(self, content):
        messages = [
            ("system", self.setup_message),
            ("human", content)
            ]
        result = self.llm.invoke(messages)
        return result.content[0]['text']
        
    def get_git_history(self):
        dirhistory = []
        for d in self.dirs:
            print(d)
            # TODO : last 7 days only (or generalize and get correct since date
            result = subprocess.run(
                ["git", "log", "--patch", "--since", "2026-11-01"], 
                capture_output=True, 
                text=True,
                check=True,
                cwd=d
            )
            print(result)
            dirhistory.append( (d, result.stdout) )
            
        return "\n\n\n".join([self.summarize_one_dir(t[1])
                              for t in dirhistory])

    def summarize_one_dir(self, git_history):
        return self._get_llm_response(git_history)
        

if __name__ == "__main__":
    report = StatusReport(sys.argv[1:])

    print(report.get_git_history())

    
