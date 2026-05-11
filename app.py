import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.title("Network Tool")



st.header("Analyse de réseau")

network = st.text_input(
    "Entrez une adresse réseau CIDR",
    placeholder="192.168.1.0/24"
)

if st.button("Analyser"):

    r = requests.get(
        f"{API_URL}/network/info",
        params={"network": network}
    )

    if r.status_code == 200:

        data = r.json()

        st.success("Analyse réussie")

        st.write(f"Network Address : {data['network_address']}")
        st.write(f"Broadcast Address : {data['broadcast_address']}")
        st.write(f"Gateway : {data['gateway']}")
        st.write(f"Number of Hosts : {data['num_hosts']}")

        df = pd.DataFrame(
            data["hosts"],
            columns=["First 5 Hosts"]
        )

        st.table(df)

    else:
        st.error(r.json()["detail"])



st.header("Résolution MAC")

ip = st.text_input(
    "Entrez une adresse IP",
    placeholder="192.168.1.1"
)

if st.button("Résoudre"):

    r = requests.get(
        f"{API_URL}/mac",
        params={"ip": ip}
    )

    if r.status_code == 200:

        data = r.json()

        st.success("Adresse MAC trouvée")
        st.write(f"IP : {data['ip']}")
        st.write(f"MAC : {data['mac']}")

    elif r.status_code == 404:
        st.warning("Host not found or unreachable")

    else:
        st.error("Erreur")