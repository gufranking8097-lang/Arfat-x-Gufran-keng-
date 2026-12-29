class _Cloud:
    mode = 'local-stub'
    def is_configured(self): return False
    def sync_user_dir(self, *a, **k): 
        class M: files=[]; updated_at='stub'
        return M()
    def delete_file(self, *a, **k): pass
    def delete_user_prefix(self, *a, **k): pass
cloud = _Cloud()
