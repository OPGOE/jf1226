import streamlit as st

# 页面基础配置
st.set_page_config(
    page_title="个人简历生成器",
    page_icon="📝",
    layout="wide"
)

# 自定义CSS：优化简历预览样式，添加淡蓝色主题
st.markdown("""
<style>
/* 全局背景 */
.main {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

/* 侧边栏样式 */
.css-1d391kg {
    background: linear-gradient(180deg, #e3f2fd 0%, #bbdefb 100%);
}

/* 输入区域背景 */
.stColumn:first-child {
    background: rgba(227, 242, 253, 0.3);
    border-radius: 15px;
    padding: 20px;
    margin-right: 10px;
}

/* 预览区域背景 */
.stColumn:last-child {
    background: #ffffff;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

/* 简历卡片样式 */
.resume-card {
    border: none;
    border-radius: 15px;
    padding: 25px;
    margin-top: 0;
    background: #ffffff;
    box-shadow: none;
}

/* 技能条样式 */
.skill-bar {
    height: 12px;
    border-radius: 6px;
    background: linear-gradient(90deg, #e3f2fd 0%, #bbdefb 100%);
    margin: 8px 0 15px 0;
    overflow: hidden;
}

.skill-fill {
    height: 100%;
    border-radius: 6px;
    background: linear-gradient(90deg, #2196f3 0%, #1976d2 100%);
    box-shadow: 0 2px 4px rgba(33, 150, 243, 0.3);
}

/* 经历和教育项目样式 */
.exp-item, .edu-item {
    border-left: 4px solid #2196f3;
    padding-left: 20px;
    margin: 15px 0;
    background: linear-gradient(90deg, rgba(33, 150, 243, 0.05) 0%, rgba(33, 150, 243, 0.02) 100%);
    border-radius: 0 10px 10px 0;
    padding: 15px 20px;
}

/* 语言能力项目样式 */
.language-item {
    margin: 12px 0;
    padding: 10px;
    background: rgba(227, 242, 253, 0.3);
    border-radius: 8px;
}

/* 头部容器样式 */
.header-container {
    display: flex;
    align-items: flex-start;
    gap: 25px;
    margin-bottom: 25px;
    margin-top: 0;
    padding: 20px;
    background: linear-gradient(135deg, #e3f2fd 0%, #f3e5f5 100%);
    border-radius: 15px;
}

/* 姓名样式 */
.name-align {
    margin-top: 0;
    margin-bottom: 8px;
    padding-left: 0;
    color: #1565c0;
    font-weight: bold;
}

/* 标题样式 */
h1, h2, h3 {
    color: #1565c0 !important;
}

/* 子标题样式 */
.stSubheader {
    color: #1976d2 !important;
    background: linear-gradient(90deg, rgba(33, 150, 243, 0.1) 0%, transparent 100%);
    padding: 10px 15px;
    border-radius: 8px;
    border-left: 4px solid #2196f3;
}

/* 输入框样式 */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.9) !important;
    border: 1px solid #bbdefb !important;
    border-radius: 8px !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #2196f3 !important;
    box-shadow: 0 0 0 2px rgba(33, 150, 243, 0.2) !important;
}

/* 按钮样式 */
.stButton > button {
    background: linear-gradient(45deg, #2196f3 0%, #1976d2 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 10px rgba(33, 150, 243, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 15px rgba(33, 150, 243, 0.4) !important;
}

/* 滑块样式 */
.stSlider > div > div > div > div {
    background: #2196f3 !important;
}

/* 多选框样式 */
.stMultiSelect > div > div {
    background: rgba(255, 255, 255, 0.9) !important;
    border: 1px solid #bbdefb !important;
    border-radius: 8px !important;
}

/* 警告框样式 */
.stWarning {
    background: linear-gradient(90deg, #fff3e0 0%, #ffe0b2 100%) !important;
    border-left: 4px solid #ff9800 !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)

# 初始化会话状态
if "preview_ready" not in st.session_state:
    st.session_state.preview_ready = False

# 分栏：左侧输入，右侧预览
input_col, preview_col = st.columns([1, 2], gap="large")

# ---------------------- 左侧输入区 ----------------------
with input_col:
    st.subheader("📋 个人信息填写")
    
    # 基础信息
    name = st.text_input("姓名*", placeholder="请输入你的姓名", key="name")
    gender = st.selectbox("性别", ["男", "女", "其他"], key="gender")
    age = st.slider("年龄", 18, 60, 25, key="age")
    birth_date = st.date_input("出生日期", key="birth_date")
    phone = st.text_input("手机号码", placeholder="138****1234", key="phone")
    email = st.text_input("电子邮箱", placeholder="example@xxx.com", key="email")
    address = st.text_input("居住地址", placeholder="请输入居住地址", key="address")
    expected_salary = st.text_input("期望薪资", placeholder="如：8000-12000元/月", key="expected_salary")

    # 新增：学历信息
    st.subheader("🎓 学历信息")
    education = st.selectbox("最高学历*", ["高中", "大专", "本科", "硕士", "博士", "其他"], key="education")
    school = st.text_input("毕业院校", placeholder="请输入毕业院校", key="school")
    major = st.text_input("所学专业", placeholder="请输入所学专业", key="major")
    graduate_time = st.text_input("毕业时间", placeholder="如：2023-06", key="graduate_time")
    
    # 头像上传
    st.subheader("🖼️ 头像上传")
    avatar = st.file_uploader("选择头像（PNG/JPG）", type=["png", "jpg", "jpeg"], key="avatar")
    
    # 个人简介
    st.subheader("✍️ 个人简介")
    intro = st.text_area("自我描述（300字内）", placeholder="请简要介绍自己", height=100, key="intro")
    
    # 专业技能
    st.subheader("💻 专业技能")
    skill_options = [
        "Python", "Java", "C++", "JavaScript", "HTML/CSS", "SQL", "MySQL", "PostgreSQL",
        "React", "Vue.js", "Node.js", "Spring Boot", "Django", "Flask", "Git", "Linux",
        "Docker", "AWS", "数据分析", "机器学习", "人工智能", "Web开发", "移动开发",
        "UI/UX设计", "Photoshop", "Illustrator", "AutoCAD", "SolidWorks", "MATLAB",
        "R语言", "Excel", "PowerPoint", "项目管理", "团队协作", "沟通能力"
    ]
    selected_skills = st.multiselect("选择你的专业技能", skill_options, key="selected_skills")
    
    # 为选中的技能设置掌握度和水平
    skill_scores = {}
    skill_levels = {}
    for skill in selected_skills:
        col1, col2 = st.columns(2)
        with col1:
            skill_levels[skill] = st.selectbox(f"{skill}水平", ["入门", "基础", "熟练", "精通"], key=f"skill_level_{skill}")
        with col2:
            skill_scores[skill] = st.slider(f"{skill} 掌握度(%)", 0, 100, 70, key=f"skill_score_{skill}")

    # 新增：语言能力
    st.subheader("🗣️ 语言能力")
    language_options = [
        "英语", "日语", "韩语", "法语", "德语", "西班牙语", "俄语", "阿拉伯语",
        "意大利语", "葡萄牙语", "泰语", "越南语", "印地语", "粤语", "闽南语"
    ]
    selected_languages = st.multiselect("选择你掌握的语言", language_options, key="selected_languages")
    
    # 为选中的语言设置水平和掌握度
    language_levels = {}
    language_scores = {}
    for lang in selected_languages:
        col1, col2 = st.columns(2)
        with col1:
            language_levels[lang] = st.selectbox(f"{lang}水平", ["入门", "基础", "熟练", "精通"], key=f"lang_level_{lang}")
        with col2:
            language_scores[lang] = st.slider(f"{lang}掌握度(%)", 0, 100, 60, key=f"lang_score_{lang}")
    
    # 工作经历
    st.subheader("💼 工作经历")
    exp_company = st.text_input("公司名称", placeholder="如：XX科技有限公司", key="exp_company")
    exp_position = st.text_input("职位", placeholder="如：Python开发工程师", key="exp_position")
    exp_desc = st.text_area("工作描述", placeholder="职责与成果", height=80, key="exp_desc")

    # 预览触发条件
    if name.strip() and education:
        st.session_state.preview_ready = True
    else:
        st.session_state.preview_ready = False

# ---------------------- 右侧预览区 ----------------------
with preview_col:
    st.subheader("📄 简历实时预览")
    
    if st.session_state.preview_ready:
        # 头像+基础信息行 - 姓名在头像上方的紧密布局
        head1, head2 = st.columns([1, 3], gap="small")
        with head1:
            # 姓名在头像正上方，紧密排列
            st.markdown(f"<h2 style='text-align: left; margin: 0; padding: 0; color: #ffffff;'>{name}</h2>", unsafe_allow_html=True)
            if avatar:
                st.image(avatar, width=250)
            else:
                st.image("https://via.placeholder.com/250/ffffff/666666?text=头像", width=250)
        with head2:
            st.write(f"**性别**：{gender}")
            st.write(f"**年龄**：{age}岁")
            st.write(f"**出生日期**：{birth_date if birth_date else '未填写'}")
            st.write(f"**学历**：{education}")
            st.write(f"**电话**：{phone if phone else '未填写'}")
            st.write(f"**邮箱**：{email if email else '未填写'}")
            st.write(f"**地址**：{address if address else '未填写'}")
            st.write(f"**期望薪资**：{expected_salary if expected_salary else '未填写'}")
        
        st.divider()
        
        # 学历信息预览
        st.subheader("🎓 学历背景")
        st.write(f"**最高学历**：{education}")
        if school:
            st.write(f"**毕业院校**：{school}")
        if major:
            st.write(f"**所学专业**：{major}")
        if graduate_time:
            st.write(f"**毕业时间**：{graduate_time}")
        
        st.divider()
        
        # 个人简介
        st.subheader("个人简介")
        st.write(intro if intro.strip() else "暂未填写个人简介")
        
        st.divider()
        
        # 专业技能
        st.subheader("专业技能")
        if selected_skills:
            for skill in selected_skills:
                st.write(f"**{skill}**：{skill_levels[skill]} - {skill_scores[skill]}%")
                st.markdown(f'<div class="skill-bar"><div class="skill-fill" style="width:{skill_scores[skill]}%"></div></div>', unsafe_allow_html=True)
        else:
            st.write("暂未填写专业技能")
        
        st.divider()
        
        # 语言能力预览
        st.subheader("语言能力")
        if selected_languages:
            for lang in selected_languages:
                st.markdown('<div class="language-item">', unsafe_allow_html=True)
                st.write(f"**{lang}**：{language_levels[lang]} - {language_scores[lang]}%")
                st.markdown(f'<div class="skill-bar"><div class="skill-fill" style="width:{language_scores[lang]}%"></div></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.write("暂未填写语言能力信息")
        
        st.divider()
        
        # 工作经历
        st.subheader("💼 工作经历")
        if exp_company and exp_position:
            st.markdown('<div class="exp-item">', unsafe_allow_html=True)
            st.write(f"**公司名称**：{exp_company}")
            st.write(f"**职位**：{exp_position}")
            st.write(f"**工作描述**：{exp_desc if exp_desc.strip() else '暂未填写工作描述'}")
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.write("暂未填写工作经历")
        
    else:
        st.warning("⚠️ 请先填写【姓名*】和【最高学历*】，才能生成简历预览")