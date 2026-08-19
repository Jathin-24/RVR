
try:
    import sentence_transformers
    with open("check_st.txt", "w") as f:
        f.write("INSTALLED")
except ImportError:
    with open("check_st.txt", "w") as f:
        f.write("NOT_INSTALLED")
except Exception as e:
    with open("check_st.txt", "w") as f:
        f.write(str(e))
