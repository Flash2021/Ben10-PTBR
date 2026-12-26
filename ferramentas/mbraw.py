import struct
def mb_info(o):
    """lê m_Script e m_Name do MonoBehaviour cru (Unity 5.6, little endian)"""
    r=o.get_raw_data() if hasattr(o,'get_raw_data') else o.raw_data
    # m_GameObject (4+8), m_Enabled (1 + align 3), m_Script (4+8), m_Name
    sfid,spid=struct.unpack_from('<iq',r,16)
    n=struct.unpack_from('<i',r,28)[0]
    name=r[32:32+n].decode('utf-8','replace') if 0<=n<512 else ''
    cls=''
    try:
        s=o.assets_file.objects[spid] if sfid==0 else None
        if sfid!=0:
            ext=o.assets_file.externals[sfid-1]
            env=o.assets_file.environment
            for fn,f in env.files.items():
                if fn.lower().endswith(ext.path.lower().split('/')[-1]):
                    s=f.objects[spid]; break
        if s: cls=s.read().m_ClassName
    except Exception as e: cls='?'
    return cls,name,r
