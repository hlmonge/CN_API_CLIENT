import streamlit as st
import pandas as pd
from api_client import obtener_usuarios_api
from database import crear_tabla, guardar_usuarios, consultar_usuarios, eliminar_usuarios


st.set_page_config(page_title="Usuarios API", page_icon=":guardsman:", layout="wide")
st.title("Usuarios API - Henry Luis Monge")
st.header("Aplicación para consultar y almacenar usuarios de una API externa", divider="rainbow")
st.write("Esta aplicación permite consultar usuarios de una API externa, almacenarlos en una base de datos SQLite y realizar operaciones CRUD sobre ellos.")


crear_tabla()


menu = st.sidebar.selectbox(
    "Seleccionar opción",
    [
        "Inicio", "Consumir API", "Ver la base de datos", "Buscar los usuarios", "Eliminar usuarios"
    ]
)

if menu == "Inicio":
    st.subheader("Bienvenido a la aplicación de usuarios API")
    st.write("En esta aplicación puedes consultar usuarios de una API externa, almacenarlos en una base de datos SQLite y realizar operaciones CRUD sobre ellos.")
    st.write("Selecciona una opción del menú lateral para comenzar.")
    
elif menu == "Consumir API":
    st.subheader("Consumir API externa")
    st.write("API utilizada")
    st.code("https://jsonplaceholder.typicode.com/users")
    
    if st.button("Obtener usuarios de la API"):
        usuarios = obtener_usuarios_api()
        if usuarios:
            guardar_usuarios(usuarios)
            st.success("Usuarios obtenidos y almacenados en la base de datos.")
        else:
            st.error("No se pudieron obtener los usuarios de la API.")

elif menu == "Ver la base de datos":
    st.subheader("Ver la base de datos de usuarios")
    usuarios = consultar_usuarios()
    if usuarios:
        df = pd.DataFrame(usuarios, columns=["ID", "Nombre", "Usuario", "Correo", "Ciudad", "Teléfono", "Sitio web"])
        st.dataframe(df)
        
        st.markdown("### Total de usuarios almacenados:")
        st.metric("Total de usuarios", len(usuarios))
    else:
        st.warning("No hay usuarios almacenados en la base de datos.")
        
elif menu == "Buscar los usuarios":
    st.subheader("Buscar usuarios en la base de datos")
    usuarios = consultar_usuarios()
    if usuarios:
        df = pd.DataFrame(usuarios, columns=["ID", "Nombre", "Usuario", "Correo", "Ciudad", "Teléfono", "Sitio web"])
        busqueda = st.text_input("Buscar por nombre, usuario o correo:")
        if busqueda:
            resultados = df[df.apply(lambda row: busqueda.lower() in row.astype(str).str.lower().to_string(), axis=1)]
            if not resultados.empty:
                st.dataframe(resultados)
            else:
                st.warning("No se encontraron usuarios que coincidan con la búsqueda.")
        else:
            st.info("Ingresa un término de búsqueda para filtrar los usuarios.")
    else:
        st.warning("No hay usuarios almacenados en la base de datos.")

elif menu == "Eliminar usuarios":
    st.subheader("Eliminar usuarios de la base de datos")
    
    tabla = st.empty()

    usuarios = consultar_usuarios()
    df = pd.DataFrame(
        usuarios,
        columns=[
            "ID",
            "Nombre",
            "Usuario",
            "Correo",
            "Ciudad",
            "Teléfono",
            "Sitio web",
        ],
    )

    tabla.dataframe(df)

    usuario_id = st.number_input("Ingresa el ID del usuario a eliminar:", step=1)
    if st.button("Eliminar usuario por ID"):
        
        filas = eliminar_usuarios(int(usuario_id))
        
        if filas > 0:
            st.success(f"Usuario con ID {usuario_id} eliminado correctamente.")
            
            usuarios = consultar_usuarios()
            
            df = pd.DataFrame(
            usuarios,
            columns=[
                "ID",
                "Nombre",
                "Usuario",
                "Correo",
                "Ciudad",
                "Teléfono",
                "Sitio web",
                ],
            )
            
            tabla.dataframe(df)

        else:
            st.error(f"No existe un usuario con ID {usuario_id}.")
        

    if st.button("Eliminar todos los usuarios"):
        eliminar_usuarios()
        st.success("Todos los usuarios han sido eliminados de la base de datos.")
        

        usuarios = consultar_usuarios()
        df = pd.DataFrame(
            usuarios,
            columns=[
                "ID",
                "Nombre",
                "Usuario",
                "Correo",
                "Ciudad",
                "Teléfono",
                "Sitio web",
            ],
        )

        tabla.dataframe(df)
        
        tabla = st.empty()

else:
    st.warning("No hay usuarios almacenados en la base de datos.")

