from backend.core.database import supabase

result = (
    supabase
    .table("resume_history")
    .select("*")
    .execute()
)

print("Connection successful!")
print(result.data)