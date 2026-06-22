from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

SERVICES = [
    {
        "name": "fictional-payments-api",
        "local_path": ROOT / "_sources" / "fictional-payments-api" / "docs" / "playbooks",
        "target_path": ROOT / "docs" / "playbooks" / "fictional-payments-api",
        "repo_url": "https://github.com/marykay25/fictional-payments-api",
    },
    {
        "name": "fictional-identity-api",
        "local_path": ROOT / "_sources" / "fictional-identity-api" / "docs" / "playbooks",
        "target_path": ROOT / "docs" / "playbooks" / "fictional-identity-api",
        "repo_url": "https://github.com/marykay25/fictional-identity-api",
    },
]

def copy_service_docs():
    total_files = 0
    
    for service in SERVICES:
        source = service["local_path"]
        target = service["target_path"]
        
        # Validate source exists
        if not source.exists():
            print(f"⚠️  Skipping {service['name']}: source not found at {source}")
            continue
        
        print(f"📋 Processing {service['name']}...")

        if target.exists():
            shutil.rmtree(target)

        target.mkdir(parents=True, exist_ok=True)

        files_copied = 0
        for md_file in source.glob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            edit_url = f'{service["repo_url"]}/edit/main/docs/playbooks/{md_file.name}'
            source_note = f'\n\n---\n\n[Edit this page in the source repository]({edit_url})\n'

            (target / md_file.name).write_text(content + source_note, encoding="utf-8")
            files_copied += 1
            total_files += 1
        
        print(f"   ✓ Copied {files_copied} file(s)")
    
    return total_files

if __name__ == "__main__":
    try:
        total = copy_service_docs()
        print(f"\n✅ Aggregation complete! {total} file(s) processed.")
    except Exception as e:
        print(f"\n❌ Error during aggregation: {e}")
        exit(1)