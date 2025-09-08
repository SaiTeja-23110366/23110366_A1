from pydriller import Repository
import sys

def main():
    repo_url = 'https://github.com/ishepard/pydriller.git'
    try:
        for i, commit in enumerate(Repository(repo_url).traverse_commits()):
            print(f"Commit: {commit.hash}")
            print("Message:", commit.msg.splitlines()[0] if commit.msg else "<no message>")
            print("Parents:", commit.parents)

            # Updated: use modified_files
            files = [m.new_path for m in commit.modified_files if m.new_path][:10]
            print("Files changed:", files)

            if i >= 0:  # stop after first commit
                break
        print("\nPyDriller smoke test completed successfully.")
    except Exception as e:
        print("ERROR: PyDriller smoke test failed.")
        print(repr(e))
        sys.exit(2)

if __name__ == '__main__':
    main()

