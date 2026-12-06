"""Shared formatting helpers."""
def human_size(num_bytes):
    size=float(num_bytes)
    for unit in ('B','KB','MB','GB','TB','PB'):
        if size<1024 or unit=='PB': return f'{size:.2f} {unit}'
        size/=1024
