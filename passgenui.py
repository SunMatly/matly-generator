# gen_pass.py
import streamlit as st
from streamlit_authenticator.utilities.hasher import Hasher

# កំណត់ទម្រង់ទំព័រ
st.set_page_config(page_title="Matly Hash Generator", page_icon="🔐", layout="centered")

# UI Header
st.title("🔐 Password Hash Generator")
st.markdown("បញ្ចូល Password របស់អ្នកនៅខាងក្រោម (មួយបន្ទាត់សម្រាប់ Password មួយ) ដើម្បីបំប្លែងទៅជា Hash កូដ សម្រាប់យកទៅប្រើប្រាស់នៅក្នុង Google Sheet ឬ Database។")

# ប្រអប់សម្រាប់វាយបញ្ចូល Passwords
passwords_input = st.text_area(
    "✍️ បញ្ចូល Passwords ទីនេះ (មួយបន្ទាត់មួយ):", 
    value="Kanha27022026$$\nVipUser2024\nLoveMatly\nchandarvuth838", 
    height=150
)

# ប៊ូតុងដំណើរការ
if st.button("🚀 បង្កើត Hash កូដ (Generate)", type="primary", use_container_width=True):
    if passwords_input.strip():
        # បំបែកអក្សរតាមបន្ទាត់នីមួយៗ និងលុបចន្លោះទទេ
        my_passwords = [p.strip() for p in passwords_input.split('\n') if p.strip()]
        
        if my_passwords:
            with st.spinner("កំពុងដំណើរការបំប្លែង (Hashing)..."):
                # កូដបង្កើត Hash 
                hashed_passwords = Hasher.hash_list(my_passwords)
                
                st.success(f"✅ បានបង្កើត Hash សម្រាប់ Passwords ចំនួន {len(my_passwords)} ដោយជោគជ័យ!")
                
                st.markdown("### 📋 លទ្ធផល (ចុចសញ្ញា Copy នៅជ្រុងកូដដើម្បីយកទៅប្រើ):")
                
                # បង្ហាញលទ្ធផលឱ្យងាយស្រួល Copy
                for plain, hashed in zip(my_passwords, hashed_passwords):
                    with st.container(border=True):
                        st.markdown(f"**🔑 Password ដើម :** `{plain}`")
                        st.caption("🔒 Hash កូដ :")
                        st.code(hashed, language="text")
        else:
            st.warning("⚠️ សូមបញ្ចូលយ៉ាងហោចណាស់មួយ Password។")
    else:
        st.warning("⚠️ សូមកុំទុកប្រអប់ឱ្យនៅទទេ សូមបញ្ចូល Password ជាមុនសិន។")