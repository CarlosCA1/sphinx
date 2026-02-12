from distutils.core import setup
from setuptools import setup

setup(name = "Aplicación de exemplo de distribución",
      version = "0.1",
      description="Exemplo de uso de distutils",
      long_description="""Descrición longa do proxecto, con explicación en
      varias liñas formando parte da documentación
      do paquete distribuíble.""",
      author="Carlos",
      author_email="ccostasalonso@danielcastelao.org",
      license="GLP",
      scripts=["Lanzador"],
      py_modules = ["apoio", "main"],
      )