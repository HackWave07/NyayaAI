import streamlit as st
from datetime import datetime
from collections import Counter

# ======================================================
# AI COMMENT DETECTION (EN + HI + Hinglish)
# ======================================================

SEXUAL_KEYWORDS = [
    "link", "mms", "leaked", "leak", "sex video", "private video",
    "send video", "send mms", "video bhejo", "link bhejo",
    "full video", "real video", "original video"
]

HARASSMENT_KEYWORDS = [
    "characterless", "shame", "cheap", "disgusting",
    "bad girl", "gandi", "besharam"
]

def detect_comment(comment: str):
    text = comment.lower()

    sexual_matches = [kw for kw in SEXUAL_KEYWORDS if kw in text]
    harassment_matches = [kw for kw in HARASSMENT_KEYWORDS if kw in text]

    if sexual_matches:
        confidence = min(0.6 + len(sexual_matches) * 0.15, 0.95)
        return {
            "type": "Sexual Exploitation",
            "severity": "High",
            "confidence": round(confidence, 2),
            "reason": "Detected request for private / sexual content",
            "keywords": sexual_matches
        }

    if harassment_matches:
        confidence = min(0.5 + len(harassment_matches) * 0.2, 0.9)
        return {
            "type": "Harassment",
            "severity": "Medium",
            "confidence": round(confidence, 2),
            "reason": "Detected abusive or shaming language",
            "keywords": harassment_matches
        }

    return {
        "type": "Normal",
        "severity": "Low",
        "confidence": 0.3,
        "reason": "No harmful language detected",
        "keywords": []
    }

# ======================================================
# EMOTIONAL + EDUCATIONAL ENGINE ❤️
# ======================================================

def generate_education_message(category, confidence, yt, ig):

    if confidence < 0.75:
        return (
            "ℹ️ Please pause and think.\n\n"
            "Many videos shared online are fake or manipulated. "
            "Asking for such content may seem harmless, but it can deeply hurt someone.\n\n"
            "थोड़ी जागरूकता हमें बेहतर इंसान बनाती है।\n\n"
            f"🎥 Learn more:\n{yt}"
        )

    if confidence < 0.85:
        return (
            "⚠️ This behavior is harmful.\n\n"
            "Requesting or spreading private or fake videos causes severe emotional trauma.\n\n"
            "यह व्यवहार भारत में कानूनन अपराध की श्रेणी में आता है।\n\n"
            f"🎥 Please understand the impact:\n{ig}"
        )

    return (
        "🚨 Serious Warning.\n\n"
        "This comment promotes sexual exploitation. "
        "Such actions have destroyed many lives.\n\n"
        "भारत में यह एक दंडनीय अपराध है।\n\n"
        f"🎥 Watch this awareness video:\n{yt}"
    )

# ======================================================
# STEP 9: REPORT BUILDER
# ======================================================

def build_report_payload(item):
    return {
        "case_type": "Online Sexual Harassment / Exploitation",
        "detected_category": item["type"],
        "severity": item["severity"],
        "confidence_score": item["confidence"],
        "ai_reason": item["reason"],
        "trigger_keywords": item["keywords"],
        "comment_text": item["comment"],
        "detected_at": item["time"].isoformat(),
        "platform": "Instagram (via NyayaAI)",
        "action_taken": "Reported for platform review",
        "privacy_note": "No personal data collected"
    }

# ======================================================
# STREAMLIT CONFIG
# ======================================================

st.set_page_config(page_title="NyayaAI", layout="wide")

# 🚧 PILOT / DEMO BANNER
st.markdown(
    """
    <div style="
        background-color:#1f2933;
        color:#f9fafb;
        border-left:6px solid #f59e0b;
        padding:16px;
        margin-bottom:20px;
        border-radius:8px;
        font-size:15px;
        line-height:1.6;
    ">
        <strong style="font-size:16px;">🚧 Pilot / Demo Version</strong><br>
        NyayaAI is currently running as a <b>research and education pilot</b>.<br>
        This tool is intended for awareness, testing, and feedback purposes only.<br><br>
        🔹 No automatic enforcement<br>
        🔹 No identity tracking<br>
        🔹 Human-in-the-loop moderation only
    </div>
    """,
    unsafe_allow_html=True
)


# Sidebar – Creator Settings
st.sidebar.title("⚙️ Creator Settings")

youtube_link = st.sidebar.text_input(
    "YouTube Awareness Video",
    "https://youtube.com/your-awareness-video"
)

instagram_link = st.sidebar.text_input(
    "Instagram Awareness Reel",
    "https://instagram.com/your-awareness-reel"
)

# Tabs
tab_creator, tab_ngo, tab_public = st.tabs(
    ["🛡️ Creator Dashboard", "🤝 NGO Dashboard", "🌍 Public Awareness"]
)

# ======================================================
# CREATOR DASHBOARD
# ======================================================
with tab_creator:
    st.title("🛡️ NyayaAI – Creator Moderation Dashboard")
    st.caption("AI-assisted • Explainable • Human-in-the-loop")

    incoming_comments = [
        "link bhejo",
        "send mms",
        "characterless girl",
        "support you",
        "real video hai kya"
    ]

    flagged = []

    for c in incoming_comments:
        res = detect_comment(c)
        if res["type"] != "Normal":
            flagged.append({
                "comment": c,
                **res,
                "time": datetime.utcnow()
            })

    severity_icon = {"High": "🔴", "Medium": "🟠", "Low": "🟢"}

    for i, item in enumerate(flagged):
        st.markdown(f"### 💬 Comment: `{item['comment']}`")

        st.markdown("#### 🧠 AI Detection Result")
        st.write(
            f"""
            **Category:** {item['type']}  
            **Severity:** {severity_icon[item['severity']]} {item['severity']}  
            **Confidence:** {int(item['confidence']*100)}%  
            **Reason:** {item['reason']}  
            **Detected Keywords:** {", ".join(item['keywords'])}
            """
        )

        col1, col2, col3 = st.columns(3)

        if col1.button("📢 Educate", key=f"edu_{i}"):
            st.text_area(
                "Education Message (Editable)",
                generate_education_message(
                    item["type"],
                    item["confidence"],
                    youtube_link,
                    instagram_link
                ),
                height=260
            )

        if col2.button("🗑️ Delete", key=f"del_{i}"):
            st.warning("Comment deleted (simulated)")

        if col3.button("🚩 Report", key=f"rep_{i}"):
            report_data = build_report_payload(item)

            st.error("Report prepared for platform & authorities")

            st.download_button(
                label="⬇️ Download Evidence Report (JSON)",
                data=str(report_data),
                file_name=f"nyayaai_report_{i}.json",
                mime="application/json"
            )

        st.divider()

# ======================================================
# NGO DASHBOARD
# ======================================================
with tab_ngo:
    st.title("🤝 NGO Dashboard")
    st.caption("Anonymous • Explainable • Evidence-ready")

    if not flagged:
        st.info("No harmful activity detected yet.")
    else:
        total = len(flagged)
        types = Counter([f["type"] for f in flagged])
        severities = Counter([f["severity"] for f in flagged])

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Harmful Comments", total)
        col2.metric("Sexual Exploitation", types.get("Sexual Exploitation", 0))
        col3.metric("Harassment", types.get("Harassment", 0))

        st.subheader("📊 Severity Distribution")
        st.bar_chart(severities)

        st.subheader("🔑 Common Trigger Keywords")
        keyword_counter = Counter(
            kw for f in flagged for kw in f["keywords"]
        )
        st.table(keyword_counter.most_common())

        st.subheader("📄 Evidence Summary")
        ngo_bundle = {
            "total_cases": total,
            "type_distribution": dict(types),
            "severity_distribution": dict(severities),
            "average_confidence": round(
                sum(f["confidence"] for f in flagged) / total, 2
            ),
            "generated_at": datetime.utcnow().isoformat(),
            "privacy_note": "Aggregated & anonymized data only"
        }

        st.code(ngo_bundle)

        st.download_button(
            label="⬇️ Download NGO Evidence Summary (JSON)",
            data=str(ngo_bundle),
            file_name="nyayaai_ngo_summary.json",
            mime="application/json"
        )

# ======================================================
# PUBLIC AWARENESS MODE
# ======================================================
with tab_public:
    st.title("🌍 Public Awareness – Digital Safety Education")
    st.caption("Understand • Reflect • Act Responsibly")

    st.markdown(
        """
        This page is for **education only**.

        Many people unknowingly participate in online harm by:
        - Asking for leaked or fake videos
        - Sharing private content
        - Making abusive comments

        Use this tool to understand **why such behavior is harmful**.
        """
    )

    user_comment = st.text_area(
        "Paste a comment you have seen or want to understand:",
        placeholder="Example: link bhejo / send mms / real video hai kya"
    )

    if st.button("🔍 Analyze Comment"):
        if not user_comment.strip():
            st.warning("Please enter a comment to analyze.")
        else:
            result = detect_comment(user_comment)
            severity_icon = {"High": "🔴", "Medium": "🟠", "Low": "🟢"}

            st.markdown("### 🧠 AI Analysis Result")
            st.write(
                f"""
                **Detected Category:** {result['type']}  
                **Severity:** {severity_icon[result['severity']]} {result['severity']}  
                **Confidence:** {int(result['confidence']*100)}%  
                **Reason:** {result['reason']}
                """
            )

            if result["keywords"]:
                st.write(f"**Trigger Words:** {', '.join(result['keywords'])}")

            if result["type"] != "Normal":
                st.markdown("### ❤️ Why this is harmful")
                st.text_area(
                    "Educational Explanation",
                    generate_education_message(
                        result["type"],
                        result["confidence"],
                        youtube_link,
                        instagram_link
                    ),
                    height=260
                )
            else:
                st.success(
                    "This comment does not appear harmful. "
                    "Respectful communication helps everyone."
                )

    st.markdown(
        """
        ---
        🛑 **Important Reminder**

        Sharing or asking for private content is illegal in India.  
        Deepfake and leaked videos destroy real lives.

        **If tomorrow the victim is someone you know, would you still ask for a link?**
        """
    )

# ======================================================
# LEGAL DISCLAIMER
# ======================================================
st.markdown(
    """
    ⚖️ **Legal Disclaimer**  
    NyayaAI uses AI-assisted language pattern analysis for harm detection.  
    No identities are tracked.  
    Creators approve all actions.  
    NGOs view only anonymized, aggregated data.  
    Final enforcement is handled by platforms like Instagram.
    """
)
