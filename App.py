import streamlit as st

st.set_page_config(
    page_title="AI Hub",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#080d20,#171333,#102b45);
    color: white;
}
.main-title {
    font-size: 55px;
    font-weight: 900;
    text-align: center;
    color: #a78bfa;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 19px;
}
.tool-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid #7655dc;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 10px;
}
.tool-card h3 {
    color: #c4b5fd;
}
.stButton button {
    background: #7655dc;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

tools = [
    ["ChatGPT","AI Chatbots","AI assistant for learning and questions.","https://chatgpt.com","🤖"],
    ["Gemini","AI Chatbots","Google AI assistant.","https://gemini.google.com","✨"],
    ["Claude","AI Chatbots","AI assistant for writing and reasoning.","https://claude.ai","🧠"],
    ["Canva","AI Design","Create beautiful designs and presentations.","https://canva.com","🎨"],
    ["Leonardo AI","AI Image","Generate creative AI images.","https://leonardo.ai","🖼️"],
    ["Grammarly","AI Writing","Improve English writing.","https://grammarly.com","✍️"],
    ["GitHub Copilot","AI Coding","AI coding assistant.","https://github.com/features/copilot","💻"],
    ["Replit","AI Coding","Build projects online.","https://replit.com","👩‍💻"],
    ["Runway","AI Video","Create AI videos.","https://runwayml.com","🎬"],
    ["Perplexity","AI Research","AI-powered research assistant.","https://perplexity.ai","🔍"]
]

if "favorites" not in st.session_state:
    st.session_state.favorites = []

st.sidebar.title("🤖 AI HUB")
st.sidebar.caption("Your AI Discovery Platform")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Categories",
        "AI Chat",
        "PDF Assistant",
        "Favourites",
        "AI Finder",
        "About"
    ]
)

st.markdown(
    '<div class="main-title">✨ AI HUB</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Discover the Future of Artificial Intelligence</div>',
    unsafe_allow_html=True
)

st.write("")

def display_tool(tool):
    name, category, description, url, emoji = tool

    st.markdown(f"""
    <div class="tool-card">
        <h3>{emoji} {name}</h3>
        <p>{description}</p>
        <p>Category: {category}</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.link_button("Visit Website ↗",url,use_container_width=True)

    with c2:
        if name in st.session_state.favorites:
            if st.button("❤️ Saved",key="remove_"+name):
                st.session_state.favorites.remove(name)
                st.rerun()
        else:
            if st.button("♡ Favourite",key="add_"+name):
                st.session_state.favorites.append(name)
                st.rerun()

if page == "Home":

    st.subheader("🚀 Explore AI Tools")

    search = st.text_input(
        "🔍 Search tools",
        placeholder="Search ChatGPT, Canva, Gemini..."
    )

    category = st.selectbox(
        "Filter by category",
        ["All"] + sorted(set(t[1] for t in tools))
    )

    results = [
        t for t in tools
        if search.lower() in (t[0]+" "+t[2]+" "+t[1]).lower()
        and (category == "All" or t[1] == category)
    ]

    st.write(f"### 🌟 Available AI Tools: {len(results)}")

    for i in range(0,len(results),2):
        cols = st.columns(2)

        for j in range(2):
            if i+j < len(results):
                with cols[j]:
                    display_tool(results[i+j])

elif page == "Categories":

    st.subheader("📂 AI Categories")

    categories = sorted(set(t[1] for t in tools))

    for cat in categories:
        st.markdown(f"### ✨ {cat}")
        for tool in tools:
            if tool[1] == cat:
                display_tool(tool)

elif page == "Favourites":

    st.subheader("❤️ My Favourite Tools")

    favs = [t for t in tools if t[0] in st.session_state.favorites]

    if favs:
        for tool in favs:
            display_tool(tool)
    else:
        st.info("No favourite tools yet. Save some tools from Home!")

elif page == "AI Chat":

    st.subheader("🤖 AI Chat Assistant")
    st.write("Welcome to your personal AI Assistant!")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for chat in st.session_state.chat_history:
        with st.chat_message(chat["role"]):
            st.write(chat["content"])

    user_input = st.chat_input("Ask me anything...")

    if user_input:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        answer = "This is a demo response. Real AI integration will be added later."

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.write(answer)

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

elif page == "PDF Assistant":

    st.subheader("📄 AI PDF Assistant")
    st.write("Upload your PDF and explore its content.")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        from pypdf import PdfReader

        pdf_reader = PdfReader(uploaded_file)

        st.success("PDF uploaded successfully!")

        st.write("Total Pages:", len(pdf_reader.pages))

        pdf_text = ""

        for page_number, pdf_page in enumerate(pdf_reader.pages):
            text = pdf_page.extract_text()
            if text:
                pdf_text += text + "\n"

        st.subheader("✨ PDF Summary")

        if pdf_text.strip():
            words = pdf_text.split()

            if len(words) > 100:
                summary = " ".join(words[:100]) + "..."
            else:
                summary = pdf_text

            st.info(summary)

            st.download_button(
                "⬇️ Download Summary",
                summary,
                file_name="AI_PDF_Summary.txt"
            )

        st.subheader("📖 PDF Content")

        if pdf_text.strip():
            st.text_area(
                "Extracted Text",
                pdf_text,
                height=300
            )

            search_text = st.text_input(
                "🔍 Search inside PDF"
            )

            if search_text:
                if search_text.lower() in pdf_text.lower():
                    st.success("Text found in PDF!")
                else:
                    st.warning("Text not found.")

            st.download_button(
                "Download Extracted Text",
                pdf_text,
                file_name="pdf_content.txt"
            )

        else:
            st.warning("No readable text found in this PDF.")

elif page == "AI Finder":

    st.subheader("🔎 Find the Perfect AI Tool")

    purpose = st.selectbox(
        "What do you want to do?",
        ["Select","Learn and Ask Questions","Generate Images",
         "Write Content","Write Code","Create Videos","Research"]
    )

    recommendations = {
        "Learn and Ask Questions":["ChatGPT","Gemini","Claude"],
        "Generate Images":["Leonardo AI"],
        "Write Content":["Grammarly","ChatGPT"],
        "Write Code":["GitHub Copilot","Replit"],
        "Create Videos":["Runway"],
        "Research":["Perplexity"]
    }

    if st.button("Find My AI Tools 🚀"):
        if purpose in recommendations:
            for name in recommendations[purpose]:
                tool = next(t for t in tools if t[0] == name)
                display_tool(tool)
        else:
            st.warning("Please select your purpose.")

elif page == "About":

    st.subheader("🌐 About AI Hub")

    st.write("""
    Welcome to AI Hub!

    AI Hub is a platform to discover useful
    Artificial Intelligence tools in one place.

    Our mission is to make AI easy and accessible
    for students, developers and creators.
    """)

    st.markdown("### 💡 Our Features")
    st.write("""
    - Smart AI Search
    - AI Categories
    - Favourite Tools
    - AI Tool Finder
    - Easy Website Access
    """)

st.markdown("---")
st.markdown(
    "<center>Made with ❤️ using Python & Streamlit | AI Hub © 2026</center>",
    unsafe_allow_html=True
)
