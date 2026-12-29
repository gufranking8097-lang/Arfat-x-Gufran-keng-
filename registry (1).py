INSTANCE_ID = 'test-instance'
HOSTNAME = 'sandbox'
RECOVERY_START_TIMEOUT = 5
def discover_dependencies(*a, **k): return []
def register_project(*a, **k): pass
def mark_running(*a, **k): pass
def mark_error(*a, **k): pass
def mark_stopped(*a, **k): pass
def release_project_lock(*a, **k): pass
def refresh_project_lock(*a, **k): pass
def refresh_project_locks(): pass
def restore_project_files(*a, **k): pass
def delete_project(*a, **k): pass
def recover_projects(*a, **k): return {}
def recovery_summary_text(r): return 'Recovery skipped (stub)'
def list_projects(): return []
def set_status(*a, **k): pass
def release_all_project_locks(): pass
