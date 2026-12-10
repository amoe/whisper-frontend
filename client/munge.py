import pysrt

def munge(srt_string):
    parsed = pysrt.from_string(srt_string)
    all_text = [item.text for item in parsed]
    return '\n'.join(all_text)    
