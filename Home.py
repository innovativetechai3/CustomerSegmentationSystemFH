# *****************************
# Customer Segmentation System
# Home.py
# *****************************

# Reusable UI Functions
from Utilities import (
    home_hero,
    system_status,
    capability_cards,
    why_choose,
    workflow,
    footer
)

def show():
    # Display page hero section
    home_hero()

    # Display system status
    system_status()

    # Display project features
    capability_cards()

    # Display project benefits
    why_choose()

    # Display application workflow
    workflow()

    # Display footer
    footer()
