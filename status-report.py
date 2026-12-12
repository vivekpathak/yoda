


from langchain.agents import create_agent


class StatusReport(object):
    
    def get_git_history():
        result = subprocess.run(
            ["git", "log", "--patch", "--since=20261101"], 
            capture_output=True, 
            text=True
        )

        history = result.stdout

        return history

if __name__ == "__main__":
    report = StatusReport()

    print(report.get_git_history())

    
