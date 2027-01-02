"""Readable display of AI output: timelines for timed text, Markdown for the rest."""
import re
import streamlit as st

TIME = r"\d{1,2}:\d{2}(?::\d{2})?"

def rows(text):
    """[(start, end, text)] from lines that begin with a time; other lines join the row above."""
    found = []
    for line in text.splitlines():
        line = line.strip().lstrip("-*#•0123456789. ") if not re.match(TIME, line.strip()) else line.strip()
        m = re.search(rf"({TIME})\]?(?:\s*(?:-|–|to)\s*\[?({TIME}))?", line)
        if m and m.start() < 30:
            rest = (line[:m.start()] + line[m.end():]).strip(" []()|:*-–")
            found.append([m[1], m[2] or "", rest])
        elif found and line:
            found[-1][2] += "\n" + line
    return found

def seconds(t):
    return sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))

def markdown(text):
    st.markdown(text.replace("\n", "  \n"))

def timeline(vid, text):
    items = rows(text)
    if not items:
        return markdown(text)
    st.video(f"https://www.youtube.com/watch?v={vid}", start_time=st.session_state.get(f"at{vid}", 0))
    for i, (start, end, body) in enumerate(items):
        with st.container(border=True):
            a, b = st.columns([1, 4])
            a.button(f"▶ {start}", key=f"tl{vid}{i}", width="stretch", on_click=st.session_state.update,
                     kwargs={f"at{vid}": seconds(start)})
            with b:
                title, *more = body.split("|")
                st.markdown(f"**{title.strip()}**" if "\n" not in title else title.replace("\n", "  \n"))
                if end:
                    st.caption(f"Ends at {end}")
                for part in more:
                    markdown(part.strip())
