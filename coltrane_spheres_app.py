import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd
import math

# Page configuration
st.set_page_config(
    page_title="Coltrane's Circle & Celestial Harmony",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f4e79;
        font-size: 3em;
        margin-bottom: 0.5em;
    }
    .sub-header {
        text-align: center;
        color: #5d5d5d;
        font-size: 1.2em;
        margin-bottom: 2em;
    }
    .section-divider {
        border-top: 2px solid #e6e6e6;
        margin: 2em 0;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f0f2f6 0%, #ffffff 100%);
    }
</style>
""", unsafe_allow_html=True)

# Data definitions
circle_notes = ["C", "G", "D", "A", "E", "B", "F♯/G♭", "D♭", "A♭", "E♭", "B♭", "F"]
circle_angles = [i * 30 for i in range(12)]  # 30 degrees per step

# Circle of 4ths data (reverse order)
circle_4ths = ["C", "F", "B♭", "E♭", "A♭", "D♭", "F♯/G♭", "B", "E", "A", "D", "G"]

# Chromatic scale for proper relative minor calculation
chromatic_notes = ["C", "C#/Db", "D", "D#/Eb", "E", "F", "F#/Gb", "G", "G#/Ab", "A", "A#/Bb", "B"]

# Relative minor mapping (proper chromatic relationships)
relative_minors = {
    "C": "Am", "G": "Em", "D": "Bm", "A": "F#m", "E": "C#m", "B": "G#m",
    "F♯/G♭": "D#m", "D♭": "Bbm", "A♭": "Fm", "E♭": "Cm", "B♭": "Gm", "F": "Dm"
}

# Harmonization data - diatonic chords for each key (fixed to start at 1)
major_scale_degrees = ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
chord_qualities = ["maj", "min", "min", "maj", "maj", "min", "dim"]

# Key harmonization mapping
key_harmonizations = {
    "C": ["C", "Dm", "Em", "F", "G", "Am", "B°"],
    "G": ["G", "Am", "Bm", "C", "D", "Em", "F#°"],
    "D": ["D", "Em", "F#m", "G", "A", "Bm", "C#°"],
    "A": ["A", "Bm", "C#m", "D", "E", "F#m", "G#°"],
    "E": ["E", "F#m", "G#m", "A", "B", "C#m", "D#°"],
    "B": ["B", "C#m", "D#m", "E", "F#", "G#m", "A#°"],
    "F♯/G♭": ["F#", "G#m", "A#m", "B", "C#", "D#m", "E#°"],
    "D♭": ["Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "C°"],
    "A♭": ["Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "G°"],
    "E♭": ["Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "D°"],
    "B♭": ["Bb", "Cm", "Dm", "Eb", "F", "Gm", "A°"],
    "F": ["F", "Gm", "Am", "Bb", "C", "Dm", "E°"]
}

# Coltrane changes data
coltrane_progressions = {
    "Giant Steps": ["B", "D", "G", "B♭", "E♭", "G"],
    "Countdown": ["D", "G", "C", "F", "B♭", "E♭"],
    "Satellite": ["G", "C", "F", "B♭", "E♭", "A♭"]
}

# Planetary data for music of spheres
planetary_data = {
    "Planet": ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"],
    "Orbital_Period_Days": [88, 225, 365, 687, 4333, 10759, 30687, 60190],
    "Distance_AU": [0.39, 0.72, 1.0, 1.52, 5.20, 9.54, 19.19, 30.07],
    "Kepler_Frequency_Hz": [141.27, 221.23, 194.18, 144.72, 86.05, 147.85, 207.36, 211.44],
    "Modern_Note": ["C#", "A", "G", "D", "F#", "D", "G#", "G#"]
}

# Enhanced sidebar with professional styling
with st.sidebar:
    st.markdown("### 🎼 Navigation Menu")
    st.markdown("---")
    
    section = st.radio(
        "Select Section:",
        [
            "🏠 Introduction", 
            "📚 Music Theory Basics",
            "🔄 Circle of 5ths & 4ths", 
            "🎹 Key Harmonization", 
            "🎷 Coltrane Analysis", 
            "🪐 Music of Spheres", 
            "📜 Historical Context"
        ],
        format_func=lambda x: x,
        key="nav_section"
    )
    
    st.markdown("---")
    st.markdown("**🎯 Quick Access**")
    if st.button("🎼 Generate Chord Progression"):
        import random
        
        # Random key selection
        random_key = random.choice(circle_notes)
        
        # Random progression patterns
        progressions = [
            ("I-V-vi-IV", "Pop progression"),
            ("ii-V-I", "Jazz standard"),
            ("vi-IV-I-V", "Circle progression"),
            ("I-vi-ii-V", "Doo-wop changes"),
            ("I-IV-V-I", "Classic cadence")
        ]
        
        random_progression = random.choice(progressions)
        
        if random_key in key_harmonizations:
            chords = key_harmonizations[random_key]
            # Map Roman numerals to actual chords
            roman_to_chord = {
                "I": chords[0], "ii": chords[1], "iii": chords[2], 
                "IV": chords[3], "V": chords[4], "vi": chords[5], "vii°": chords[6]
            }
            
            # Convert progression
            pattern = random_progression[0]
            actual_chords = []
            for roman in pattern.split("-"):
                if roman in roman_to_chord:
                    actual_chords.append(roman_to_chord[roman])
            
            st.write(f"**Key:** {random_key}")
            st.write(f"**Pattern:** {pattern}")
            st.write(f"**Chords:** {' - '.join(actual_chords)}")
            st.write(f"*{random_progression[1]}*")
    
    st.markdown("---")
    st.markdown("**About This App**")
    st.markdown("*Connecting mathematics, music, and cosmos*")

# Main content based on selection
if "🏠 Introduction" in section:
    st.markdown('<h1 class="main-header">🎵 The Circle of 5ths & Music of the Spheres</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">An Interactive Journey Through Harmonic Mathematics and Celestial Resonance</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("hero.jpg",
                caption="Where Mathematics Meets Music and Cosmos",
                use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎼 What You'll Explore")
        st.markdown("""
        **🔄 Circle of 5ths & 4ths**  
        Interactive visualization of the fundamental harmonic relationships that govern Western music theory.
        
        **🎹 Key Harmonization**  
        Discover how keys relate to their constituent chords and harmonic functions.
        
        **🎷 Coltrane's Innovation**  
        Analyze John Coltrane's revolutionary use of harmonic cycles in jazz composition.
        
        **🪐 Celestial Harmony**  
        Explore the ancient concept of planetary frequencies and the Music of the Spheres.
        """)
    
    with col2:
        st.markdown("### 🎯 Learning Objectives")
        st.markdown("""
        **Mathematical Foundation**  
        Understand the mathematical ratios underlying musical harmony and their cosmic parallels.
        
        **Practical Application**  
        Apply circle-of-fifths knowledge to composition, improvisation, and harmonic analysis.
        
        **Historical Context**  
        Connect ancient philosophical concepts with modern musical innovation.
        
        **Interdisciplinary Synthesis**  
        See how patterns in music reflect larger patterns in mathematics and nature.
        """)
    
    st.markdown("---")
    
    st.markdown("### 🚀 Getting Started")
    st.markdown("""
    **New to Music Theory?** Start with **Music Theory Basics** to build foundational knowledge.
    
    **Have Some Experience?** Jump directly to the **Circle of 5ths** for interactive exploration.
    
    **Advanced Users?** Explore **Coltrane Analysis** or **Music of Spheres** for cutting-edge applications.
    """)
    
    st.info("💡 **Pro Tip:** Use the Random Key Generator in the sidebar to explore different keys as you learn!")

elif "📚 Music Theory Basics" in section:
    st.header("📚 Music Theory Fundamentals")
    st.markdown("*Essential concepts for understanding harmonic relationships*")
    
    # Basic concepts selector
    basics_topic = st.selectbox(
        "Choose a fundamental topic:",
        ["Notes & Intervals", "Scales & Modes", "Chords & Progressions", "Key Signatures", "Harmonic Function"]
    )
    
    if basics_topic == "Notes & Intervals":
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎵 The Musical Alphabet")
            st.markdown("""
            **The 12 Chromatic Notes:**
            C - C# - D - D# - E - F - F# - G - G# - A - A# - B
            
            **Enharmonic Equivalents:**
            - C# = D♭ (same pitch, different names)
            - F# = G♭
            - A# = B♭
            """)
            
            st.subheader("📏 Intervals (Distance Between Notes)")
            interval_data = {
                "Interval": ["Unison", "Minor 2nd", "Major 2nd", "Minor 3rd", "Major 3rd", 
                           "Perfect 4th", "Tritone", "Perfect 5th", "Minor 6th", "Major 6th", 
                           "Minor 7th", "Major 7th", "Octave"],
                "Semitones": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
                "Example from C": ["C", "C#", "D", "E♭", "E", "F", "F#", "G", "A♭", "A", "B♭", "B", "C"]
            }
            st.dataframe(pd.DataFrame(interval_data), use_container_width=True)
        
        with col2:
            st.subheader("🔊 Interval Quality & Sound")
            st.markdown("""
            **Perfect Intervals** (1, 4, 5, 8)
            - Sound stable and consonant
            - Form the backbone of harmony
            
            **Major/Minor Intervals** (2, 3, 6, 7)
            - Major = brighter sound
            - Minor = darker sound
            
            **The Tritone** (6 semitones)
            - Most dissonant interval
            - Creates tension that wants resolution
            - Divides the octave exactly in half
            """)
            
            # Interactive interval calculator
            st.subheader("🧮 Interval Calculator")
            root_note = st.selectbox("Root note:", chromatic_notes[:12])
            interval_names = [f"{i+1}. {interval}" for i, interval in enumerate(interval_data["Interval"])]
            interval_choice = st.selectbox("Interval:", interval_names)
            
            # Extract the interval index from the choice
            interval_size = interval_names.index(interval_choice)
            
            root_index = chromatic_notes.index(root_note)
            target_index = (root_index + interval_size) % 12
            target_note = chromatic_notes[target_index]
            
            st.success(f"**{root_note}** + **{interval_data['Interval'][interval_size]}** = **{target_note}**")
    
    elif basics_topic == "Scales & Modes":
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎼 Major Scale Construction")
            st.markdown("""
            **Formula:** W-W-H-W-W-W-H  
            (W = Whole step, H = Half step)
            
            **Scale Degrees:**
            1. Tonic (Do)
            2. Supertonic (Re)  
            3. Mediant (Mi)
            4. Subdominant (Fa)
            5. Dominant (Sol)
            6. Submediant (La)
            7. Leading Tone (Ti)
            8. Octave (Do)
            """)
            
            # Scale builder
            scale_root = st.selectbox("Build scale from:", circle_notes, key="scale_root")
            
            # Calculate major scale
            root_index = chromatic_notes.index(scale_root)
            major_pattern = [0, 2, 4, 5, 7, 9, 11]  # Major scale intervals (semitones from root)
            scale_notes = []
            
            for interval in major_pattern:
                note_index = (root_index + interval) % 12
                scale_notes.append(chromatic_notes[note_index])
            
            scale_display = " - ".join([f"{i+1}. {note}" for i, note in enumerate(scale_notes)])
            st.success(f"**{scale_root} Major Scale:**  \n{scale_display}")
        
        with col2:
            st.subheader("🌟 Modal Variations")
            st.markdown("""
            **The 7 Modes of Major Scale:**
            
            1. **Ionian** (Major) - Bright, happy
            2. **Dorian** - Minor with raised 6th
            3. **Phrygian** - Minor with lowered 2nd
            4. **Lydian** - Major with raised 4th
            5. **Mixolydian** - Major with lowered 7th
            6. **Aeolian** (Natural Minor) - Sad, dark
            7. **Locrian** - Diminished, unstable
            """)
            
            mode_selector = st.selectbox("Explore mode:", 
                ["Ionian (Major)", "Dorian", "Phrygian", "Lydian", "Mixolydian", "Aeolian (Minor)", "Locrian"])
            
            mode_patterns = {
                "Ionian (Major)": [0, 2, 4, 5, 7, 9, 11],
                "Dorian": [0, 2, 3, 5, 7, 9, 10],
                "Phrygian": [0, 1, 3, 5, 7, 8, 10],
                "Lydian": [0, 2, 4, 6, 7, 9, 11],
                "Mixolydian": [0, 2, 4, 5, 7, 9, 10],
                "Aeolian (Minor)": [0, 2, 3, 5, 7, 8, 10],
                "Locrian": [0, 1, 3, 5, 6, 8, 10]
            }
            
            pattern = mode_patterns[mode_selector]
            mode_notes = []
            for interval in pattern:
                note_index = (root_index + interval) % 12
                mode_notes.append(chromatic_notes[note_index])
            
            mode_display = " - ".join([f"{i+1}. {note}" for i, note in enumerate(mode_notes)])
            st.info(f"**{scale_root} {mode_selector}:**  \n{mode_display}")

    elif basics_topic == "Chords & Progressions":
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎹 Basic Chord Types")
            st.markdown("""
            **Triads (3-note chords):**
            - **Major:** Root + Major 3rd + Perfect 5th (4 + 3 semitones)
            - **Minor:** Root + Minor 3rd + Perfect 5th (3 + 4 semitones)  
            - **Diminished:** Root + Minor 3rd + Diminished 5th (3 + 3 semitones)
            - **Augmented:** Root + Major 3rd + Augmented 5th (4 + 4 semitones)
            
            **7th Chords (4-note chords):**
            - **Major 7:** Major triad + Major 7th
            - **Dominant 7:** Major triad + Minor 7th
            - **Minor 7:** Minor triad + Minor 7th
            - **Half-diminished:** Diminished triad + Minor 7th
            """)
            
            # Chord builder
            chord_root = st.selectbox("Chord root:", chromatic_notes[:12], key="chord_root")
            chord_type = st.selectbox("Chord type:", 
                ["Major", "Minor", "Diminished", "Augmented", "Major 7", "Dominant 7", "Minor 7"])
            
            # Chord formulas (semitones from root)
            chord_formulas = {
                "Major": [0, 4, 7],        # Root, Major 3rd, Perfect 5th
                "Minor": [0, 3, 7],        # Root, Minor 3rd, Perfect 5th
                "Diminished": [0, 3, 6],   # Root, Minor 3rd, Diminished 5th
                "Augmented": [0, 4, 8],    # Root, Major 3rd, Augmented 5th
                "Major 7": [0, 4, 7, 11],  # Major + Major 7th
                "Dominant 7": [0, 4, 7, 10], # Major + Minor 7th
                "Minor 7": [0, 3, 7, 10]   # Minor + Minor 7th
            }
            
            formula = chord_formulas[chord_type]
            root_idx = chromatic_notes.index(chord_root)
            chord_notes = []
            
            for interval in formula:
                note_idx = (root_idx + interval) % 12
                chord_notes.append(chromatic_notes[note_idx])
            
            st.success(f"**{chord_root} {chord_type}:** {' - '.join(chord_notes)}")
        
        with col2:
            st.subheader("🔄 Common Progressions")
            st.markdown("""
            **Roman Numeral Analysis:**
            - **I, IV, V** = Major chords (strong)
            - **ii, iii, vi** = Minor chords (softer)
            - **vii°** = Diminished chord (tense)
            
            **Popular Progressions:**
            """)
            
            common_progressions = {
                "I-V-vi-IV": "Pop progression (C-G-Am-F)",
                "ii-V-I": "Jazz standard (Dm-G-C)",
                "vi-IV-I-V": "Circle progression (Am-F-C-G)",
                "I-vi-ii-V": "Doo-wop changes (C-Am-Dm-G)",
                "I-VII-♭VI-♭VII": "Rock progression (C-B♭-A♭-B♭)"
            }
            
            for prog, desc in common_progressions.items():
                st.markdown(f"**{prog}:** {desc}")
            
            st.subheader("🎵 Progression Function")
            st.markdown("""
            **Tonic Function (I, vi):** Home, stability, rest
            **Subdominant Function (IV, ii):** Departure, motion away
            **Dominant Function (V, vii°):** Tension, wants to resolve to tonic
            """)

    elif basics_topic == "Key Signatures":
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔑 Sharp Keys")
            sharp_keys = ["C (0♯)", "G (1♯)", "D (2♯)", "A (3♯)", "E (4♯)", "B (5♯)", "F♯ (6♯)"]
            sharp_order = "F♯ - C♯ - G♯ - D♯ - A♯ - E♯ - B♯"
            
            st.markdown("**Order of Sharps:** " + sharp_order)
            for key in sharp_keys:
                st.markdown(f"• **{key}**")
            
            st.subheader("🔄 Flat Keys")  
            flat_keys = ["C (0♭)", "F (1♭)", "B♭ (2♭)", "E♭ (3♭)", "A♭ (4♭)", "D♭ (5♭)", "G♭ (6♭)"]
            flat_order = "B♭ - E♭ - A♭ - D♭ - G♭ - C♭ - F♭"
            
            st.markdown("**Order of Flats:** " + flat_order)
            for key in flat_keys:
                st.markdown(f"• **{key}**")
        
        with col2:
            st.subheader("💡 Memory Tricks")
            st.markdown("""
            **For Sharps:**
            - **"Father Charles Goes Down And Ends Battle"**
            - Last sharp + half step up = Major key
            - Example: 2 sharps (F♯, C♯) → C♯ + half step = D major
            
            **For Flats:**
            - **"Battle Ends And Down Goes Charles's Father"**  
            - Second-to-last flat = Major key
            - Example: 3 flats (B♭, E♭, A♭) → E♭ major
            - Exception: F major (1 flat) must be memorized
            """)
            
            # Key signature quiz
            st.subheader("🧩 Quick Quiz")
            quiz_key = st.selectbox("How many sharps/flats?", 
                ["G major", "D major", "A major", "F major", "B♭ major", "E♭ major"])
            
            answers = {
                "G major": "1 sharp (F♯)",
                "D major": "2 sharps (F♯, C♯)",
                "A major": "3 sharps (F♯, C♯, G♯)",
                "F major": "1 flat (B♭)",
                "B♭ major": "2 flats (B♭, E♭)",  
                "E♭ major": "3 flats (B♭, E♭, A♭)"
            }
            
            if st.button("Show Answer"):
                st.success(f"**{quiz_key}:** {answers[quiz_key]}")

    else:  # Harmonic Function
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("⚖️ The Three Functions")
            st.markdown("""
            **🏠 TONIC (T)**
            - **Chords:** I, vi (iii)
            - **Function:** Stability, home, resolution
            - **Feeling:** Rest, arrival, completion
            - **Example:** C major in key of C
            
            **🚀 SUBDOMINANT (S)**  
            - **Chords:** IV, ii (♭VI, ♭VII)
            - **Function:** Movement away from home
            - **Feeling:** Departure, preparation  
            - **Example:** F major in key of C
            
            **⚡ DOMINANT (D)**
            - **Chords:** V, vii° (V/x)
            - **Function:** Tension seeking resolution
            - **Feeling:** Urgency, forward motion
            - **Example:** G major in key of C
            """)
        
        with col2:
            st.subheader("🔄 Function Cycles")
            st.markdown("""
            **Basic Cycle:** T → S → D → T
            
            **Common Patterns:**
            - **T → S → T** (I → IV → I)
            - **T → D → T** (I → V → I)  
            - **S → D → T** (IV → V → I)
            - **T → S → D → T** (I → IV → V → I)
            """)
            
            # Function analyzer
            st.subheader("🔍 Analyze Progression")
            progression_input = st.text_input("Enter Roman numerals (e.g., I vi ii V):")
            
            function_map = {
                "I": "T", "i": "T", "vi": "T", "VI": "T", "iii": "T", "III": "T",
                "IV": "S", "iv": "S", "ii": "S", "II": "S", "♭VI": "S", "♭VII": "S",
                "V": "D", "v": "D", "vii°": "D", "VII": "D", "V7": "D"
            }
            
            if progression_input:
                chords = progression_input.split()
                functions = []
                for chord in chords:
                    func = function_map.get(chord, "?")
                    functions.append(func)
                
                result = " → ".join([f"{chord}({func})" for chord, func in zip(chords, functions)])
                st.info(f"**Analysis:** {result}")
                
                # Check for good voice leading
                if len(functions) > 1:
                    good_progressions = ["T-S", "S-D", "D-T", "T-D"]
                    progression_quality = []
                    
                    for i in range(len(functions)-1):
                        move = f"{functions[i]}-{functions[i+1]}"
                        if move in good_progressions:
                            progression_quality.append("✅")
                        else:
                            progression_quality.append("⚠️")
                    
                    st.write("**Voice Leading:** " + " ".join(progression_quality))

elif "🔄 Circle of 5ths & 4ths" in section:
    st.header("🔵 Interactive Circle of 5ths & 4ths")
    
    # Toggle between circles
    circle_type = st.radio("Select Circle Type:", ["5ths (Clockwise)", "4ths (Counter-clockwise)"], horizontal=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Choose which circle to display
        display_notes = circle_notes if circle_type == "5ths (Clockwise)" else circle_4ths
        direction = "5ths" if circle_type == "5ths (Clockwise)" else "4ths"
        
        # Create circle visualization
        fig = go.Figure()
        
        # Calculate positions for notes on circle
        x_coords = [np.cos(np.radians(angle - 90)) for angle in circle_angles]
        y_coords = [np.sin(np.radians(angle - 90)) for angle in circle_angles]
        
        # Add circle background
        theta = np.linspace(0, 2*np.pi, 100)
        circle_x = np.cos(theta)
        circle_y = np.sin(theta)
        
        fig.add_trace(go.Scatter(
            x=circle_x, y=circle_y,
            mode='lines',
            line=dict(color='lightgray', width=2),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Add notes as points
        fig.add_trace(go.Scatter(
            x=x_coords, y=y_coords,
            mode='markers+text',
            marker=dict(size=30, color='steelblue' if direction == "5ths" else 'darkgreen'),
            text=display_notes,
            textposition="middle center",
            textfont=dict(size=14, color='white', family='Arial Black'),
            hovertemplate='<b>%{text}</b><br>Position: %{pointNumber}<extra></extra>',
            showlegend=False
        ))
        
        # Add connecting lines for interval relationships
        line_color = 'rgba(70,130,180,0.3)' if direction == "5ths" else 'rgba(34,139,34,0.3)'
        step = 7 if direction == "5ths" else 5  # 7 semitones = 5th, 5 semitones = 4th
        
        for i in range(12):
            next_i = (i + step) % 12
            fig.add_trace(go.Scatter(
                x=[x_coords[i], x_coords[next_i]],
                y=[y_coords[i], y_coords[next_i]],
                mode='lines',
                line=dict(color=line_color, width=1),
                showlegend=False,
                hoverinfo='skip'
            ))
        
        fig.update_layout(
            title=f"Circle of {direction.title()} - {'Clockwise' if direction == '5ths' else 'Counter-clockwise'} Movement",
            showlegend=False,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5]),
            plot_bgcolor='white',
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Key Selection")
        selected_key = st.selectbox("Choose a key:", circle_notes)
        
        if direction == "5ths":
            key_index = circle_notes.index(selected_key)
            next_interval = circle_notes[(key_index + 1) % 12]
            prev_interval = circle_notes[(key_index - 1) % 12]
            st.write(f"**Selected Key:** {selected_key}")
            st.write(f"**5th Up:** {next_interval}")
            st.write(f"**5th Down:** {prev_interval}")
        else:
            key_index = circle_4ths.index(selected_key)
            next_interval = circle_4ths[(key_index + 1) % 12]
            prev_interval = circle_4ths[(key_index - 1) % 12]
            st.write(f"**Selected Key:** {selected_key}")
            st.write(f"**4th Up:** {next_interval}")
            st.write(f"**4th Down:** {prev_interval}")
        
        # Show related keys
        st.subheader("Related Keys")
        original_index = circle_notes.index(selected_key)
        st.write(f"**Relative Minor:** {relative_minors[selected_key]}")
        
        parallel_keys = [circle_notes[(original_index + i) % 12] for i in [-1, 0, 1]]
        st.write(f"**Closely Related:** {', '.join(parallel_keys)}")
        
        # Show interval explanation
        st.subheader("Interval Relationship")
        if direction == "5ths":
            st.write("**Perfect 5th:** 7 semitones")
            st.write("**Frequency Ratio:** 3:2")
            st.write("**Harmonic Series:** 2nd & 3rd harmonics")
        else:
            st.write("**Perfect 4th:** 5 semitones")
            st.write("**Frequency Ratio:** 4:3")
            st.write("**Complement:** Perfect 5th")

elif "🎹 Key Harmonization" in section:
    st.header("🎹 Diatonic Harmonization")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Key Selection")
        harmonic_key = st.selectbox("Choose key for harmonization:", circle_notes, key="harm_key")
        
        if harmonic_key in key_harmonizations:
            chords = key_harmonizations[harmonic_key]
            
            st.subheader(f"Diatonic Chords in {harmonic_key} Major")
            
            # Create harmonization table
            harm_data = {
                "Degree": [f"{i+1}" for i in range(7)],  # Start from 1
                "Roman": major_scale_degrees,
                "Chord": chords,
                "Quality": chord_qualities,
                "Function": ["Tonic", "Supertonic", "Mediant", "Subdominant", "Dominant", "Submediant", "Leading Tone"]
            }
            
            harm_df = pd.DataFrame(harm_data)
            st.dataframe(harm_df, use_container_width=True)
            
            # Chord progression examples
            st.subheader("Common Progressions")
            progressions = {
                "I-V-vi-IV": [chords[0], chords[4], chords[5], chords[3]],
                "ii-V-I": [chords[1], chords[4], chords[0]],
                "vi-IV-I-V": [chords[5], chords[3], chords[0], chords[4]],
                "I-vi-ii-V": [chords[0], chords[5], chords[1], chords[4]]
            }
            
            selected_prog = st.selectbox("Select progression:", list(progressions.keys()))
            prog_chords = progressions[selected_prog]
            st.write(f"**{selected_prog}:** {' - '.join(prog_chords)}")
            
            # Show related keys for harmonization context
            st.subheader("Key Relationships")
            st.write(f"**Relative Minor:** {relative_minors[harmonic_key]}")
            
            # Show keys with shared chords
            harm_key_index = circle_notes.index(harmonic_key)
            related_keys = [circle_notes[(harm_key_index + i) % 12] for i in [-1, 1]]
            st.write(f"**Adjacent Keys:** {', '.join(related_keys)}")
    
    with col2:
        st.subheader("Harmonization Visualization")
        
        # Create chord relationship visualization
        fig = go.Figure()
        
        # Position chords in a circle based on their scale degree (starting from 1)
        chord_angles = [i * (360/7) for i in range(7)]
        chord_x = [np.cos(np.radians(angle - 90)) * 0.8 for angle in chord_angles]
        chord_y = [np.sin(np.radians(angle - 90)) * 0.8 for angle in chord_angles]
        
        # Color coding for chord functions
        colors = ['gold', 'lightcoral', 'lightcoral', 'steelblue', 'red', 'lightcoral', 'orange']
        color_names = ['Tonic', 'Subdominant', 'Subdominant', 'Subdominant', 'Dominant', 'Subdominant', 'Dominant']
        
        # Add chords
        for i, (chord, color) in enumerate(zip(chords, colors)):
            fig.add_trace(go.Scatter(
                x=[chord_x[i]], y=[chord_y[i]],
                mode='markers+text',
                marker=dict(size=40, color=color, line=dict(width=2, color='black')),
                text=[chord],
                textposition="middle center",
                textfont=dict(size=12, color='black', family='Arial Black'),
                name=f"{major_scale_degrees[i]} - {chord}",
                hovertemplate=f'<b>{chord}</b><br>Degree: {major_scale_degrees[i]}<br>Function: {color_names[i]}<extra></extra>'
            ))
        
        # Add connecting lines for common progressions
        common_connections = [(0, 4), (4, 5), (5, 3), (3, 0), (1, 4)]  # I-V, V-vi, vi-IV, IV-I, ii-V
        
        for start, end in common_connections:
            fig.add_trace(go.Scatter(
                x=[chord_x[start], chord_x[end]],
                y=[chord_y[start], chord_y[end]],
                mode='lines',
                line=dict(color='rgba(128,128,128,0.3)', width=2),
                showlegend=False,
                hoverinfo='skip'
            ))
        
        fig.update_layout(
            title=f"Harmonic Functions in {harmonic_key} Major",
            showlegend=False,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.2, 1.2]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.2, 1.2]),
            plot_bgcolor='white',
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Function explanation
        st.subheader("Harmonic Functions")
        st.write("🟡 **Tonic:** Stable, home")
        st.write("🔵 **Subdominant:** Away from home") 
        st.write("🔴 **Dominant:** Tension, wants resolution")
        st.write("🟠 **Leading Tone:** Strong pull to tonic")

elif "🎷 Coltrane Analysis" in section:
    st.header("🎷 John Coltrane's Harmonic Innovation")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Coltrane Changes")
        st.write("""
        Coltrane revolutionized jazz harmony by using the circle of 5ths in rapid succession, 
        creating what became known as "Coltrane Changes" or "Giant Steps Changes."
        """)
        
        selected_song = st.selectbox("Analyze Coltrane Progression:", list(coltrane_progressions.keys()))
        progression = coltrane_progressions[selected_song]
        
        st.write(f"**{selected_song} Progression:**")
        st.write(" → ".join(progression))
        
        # Visualize the progression on circle
        fig = go.Figure()
        
        # Base circle
        x_coords = [np.cos(np.radians(angle - 90)) for angle in circle_angles]
        y_coords = [np.sin(np.radians(angle - 90)) for angle in circle_angles]
        
        # Add all notes (muted)
        fig.add_trace(go.Scatter(
            x=x_coords, y=y_coords,
            mode='markers+text',
            marker=dict(size=25, color='lightgray'),
            text=circle_notes,
            textposition="middle center",
            textfont=dict(size=12, color='black'),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Highlight progression notes
        prog_indices = [circle_notes.index(note) for note in progression if note in circle_notes]
        prog_x = [x_coords[i] for i in prog_indices]
        prog_y = [y_coords[i] for i in prog_indices]
        prog_notes = [circle_notes[i] for i in prog_indices]
        
        fig.add_trace(go.Scatter(
            x=prog_x, y=prog_y,
            mode='markers+text',
            marker=dict(size=35, color='red'),
            text=prog_notes,
            textposition="middle center",
            textfont=dict(size=14, color='white', family='Arial Black'),
            showlegend=False,
            name='Progression'
        ))
        
        # Connect progression with arrows
        for i in range(len(prog_x) - 1):
            fig.add_annotation(
                x=prog_x[i+1], y=prog_y[i+1],
                ax=prog_x[i], ay=prog_y[i],
                arrowhead=2, arrowsize=1, arrowwidth=3, arrowcolor='red'
            )
        
        fig.update_layout(
            title=f"{selected_song} - Harmonic Movement",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5]),
            plot_bgcolor='white',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Technical Analysis")
        
        if selected_song == "Giant Steps":
            st.write("""
            **Giant Steps Pattern:**
            - Descends in major thirds (B → G → E♭)
            - Each chord tonicized through its dominant
            - Creates maximum tonal distance
            - 16 bars, 26 chord changes
            """)
        
        st.subheader("Harmonic Rhythm")
        st.write(f"**Chord Changes per Bar:** 2-4")
        st.write(f"**Key Centers:** {len(set(progression))}")
        st.write(f"**Tonal Distance:** Maximum")
        
        st.subheader("Practice Approach")
        st.write("""
        1. Learn each key center separately
        2. Practice scalar passages through changes
        3. Focus on smooth voice leading
        4. Build up tempo gradually
        """)

elif "🪐 Music of Spheres" in section:
    st.header("🪐 Music of the Spheres")
    
    # Disclaimer
    st.warning("""
    ⚠️ **Educational Disclaimer:** The "Music of the Spheres" is a historical philosophical concept, not a scientifically validated theory. 
    The planetary frequencies shown here are calculated using Kepler's method for educational exploration of mathematical relationships 
    between orbital mechanics and musical harmony. While these calculations are mathematically accurate, they don't represent actual 
    audible sounds produced by planets. This exercise explores the intersection of mathematics, astronomy, and music theory.
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Planetary Frequencies")
        
        df = pd.DataFrame(planetary_data)
        
        # Create frequency chart
        fig = px.bar(df, x='Planet', y='Kepler_Frequency_Hz', 
                    title='Planetary Frequencies (Kepler Method)',
                    color='Kepler_Frequency_Hz',
                    color_continuous_scale='viridis')
        
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        # Show the data table
        st.subheader("Planetary Data")
        display_df = df[['Planet', 'Modern_Note', 'Kepler_Frequency_Hz', 'Distance_AU']].round(2)
        st.dataframe(display_df, use_container_width=True)
    
    with col2:
        st.subheader("Orbital Visualization")
        
        # Create a simple solar system visualization
        fig = go.Figure()
        
        # Add sun at center
        fig.add_trace(go.Scatter(
            x=[0], y=[0],
            mode='markers',
            marker=dict(size=20, color='gold'),
            name='Sun',
            text=['Sun'],
            textposition='middle center'
        ))
        
        # Add planets at their relative distances
        angles = np.linspace(0, 2*np.pi, 8, endpoint=False)
        
        for i, (planet, distance) in enumerate(zip(df['Planet'], df['Distance_AU'])):
            x = distance * np.cos(angles[i]) * 0.5  # Scale for visualization
            y = distance * np.sin(angles[i]) * 0.5
            
            fig.add_trace(go.Scatter(
                x=[x], y=[y],
                mode='markers+text',
                marker=dict(size=8, color=px.colors.qualitative.Set1[i % len(px.colors.qualitative.Set1)]),
                text=[planet[:3]],  # Abbreviated names
                textposition='top center',
                name=planet,
                hovertemplate=f'<b>{planet}</b><br>Distance: {distance} AU<br>Note: {df.iloc[i]["Modern_Note"]}<extra></extra>'
            ))
        
        fig.update_layout(
            title="Solar System - Musical Mapping",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            showlegend=False,
            height=400,
            plot_bgcolor='black'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Frequency Calculation")
        selected_planet = st.selectbox("Select Planet:", df['Planet'])
        planet_data = df[df['Planet'] == selected_planet].iloc[0]
        
        st.write(f"**Planet:** {selected_planet}")
        st.write(f"**Orbital Period:** {planet_data['Orbital_Period_Days']} days")
        st.write(f"**Distance:** {planet_data['Distance_AU']} AU")
        st.write(f"**Frequency:** {planet_data['Kepler_Frequency_Hz']:.2f} Hz")
        st.write(f"**Nearest Note:** {planet_data['Modern_Note']}")

else:  # Historical Context
    st.header("📜 Historical Context & Development")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("🏛️ Ancient Foundations")
        st.write("""
        **Pythagoras (c. 570-495 BCE)**
        
        The Greek philosopher Pythagoras discovered that musical intervals could be expressed as simple mathematical ratios. Using a monochord (single-stringed instrument), he found:
        
        - **Octave (2:1):** Halving string length doubles frequency
        - **Perfect 5th (3:2):** Most consonant interval after octave  
        - **Perfect 4th (4:3):** Complement of the perfect 5th
        
        This revelation connected mathematics directly to audible beauty, suggesting that harmony follows natural mathematical laws.
        
        **The Pythagorean Worldview**
        
        Pythagoras believed the entire cosmos operated on mathematical principles. If earthly music followed mathematical ratios, then celestial bodies—moving in perfect circular orbits—must also produce harmonious sounds based on their mathematical relationships.
        """)
        
        st.subheader("🏛️ Platonic Philosophy") 
        st.write("""
        **Plato's "Timaeus" (c. 360 BCE)**
        
        Plato expanded Pythagorean concepts in his dialogue "Timaeus," describing the creation of the universe:
        
        - **Cosmic Soul:** The universe itself has a soul structured by musical ratios
        - **Mathematical Harmony:** All creation follows geometric and harmonic proportions
        - **Celestial Music:** Planetary motions create an eternal symphony
        - **Microcosm-Macrocosm:** Earthly harmony reflects cosmic harmony
        
        This established "Music of the Spheres" as a fundamental principle of cosmic order, influencing Western thought for over 2,000 years.
        """)
        
        st.subheader("🏰 Medieval & Renaissance")
        st.write("""
        **Boethius (c. 480-524 CE)**
        
        Roman philosopher Boethius transmitted Greek mathematical music theory to medieval Europe, categorizing music into three types:
        
        - **Musica Mundana:** Music of the spheres (cosmic harmony)
        - **Musica Humana:** Human body/soul harmony  
        - **Musica Instrumentalis:** Audible music made by instruments
        
        **Medieval Universities**
        
        Music became part of the "Quadrivium" (arithmetic, geometry, astronomy, music) - the four mathematical arts required for education. This elevated music from craft to science.
        """)
    
    with col2:
        st.subheader("🔬 Renaissance Revolution")
        st.write("""
        **Johannes Kepler (1571-1630)**
        
        Kepler revolutionized both astronomy and the concept of celestial harmony:
        
        **Scientific Breakthrough:**
        - Discovered elliptical (not circular) planetary orbits
        - Formulated three laws of planetary motion
        - Replaced perfect circles with mathematical precision
        
        **"Harmonices Mundi" (Harmony of the World, 1619):**
        - Each planet has varying orbital speeds
        - Speed variations create different "pitches"
        - Planets sing individual melodies based on their orbital mechanics
        - Some planetary pairs create harmonic intervals
        
        **Kepler's Musical Cosmos:**
        - Mercury: Highest notes (fastest orbit)
        - Saturn: Lowest notes (slowest orbit)
        - Earth: Nearly monotone (stable orbit)
        - Mars: Greatest pitch variation (eccentric orbit)
        """)
        
        st.subheader("🎵 Musical Renaissance")
        st.write("""
        **Practical Application in Composition**
        
        Renaissance composers began systematically applying circle-of-fifths relationships:
        
        - **Harmonic Progression:** Moving by 5ths creates strongest voice leading
        - **Key Relationships:** Adjacent keys in circle share most chords
        - **Modulation Techniques:** Circle provides roadmap for key changes
        
        This mathematical approach to harmony laid groundwork for all subsequent Western music theory.
        """)
        
        st.subheader("🎷 Modern Jazz Innovation")
        st.write("""
        **20th Century: Coltrane's Synthesis**
        
        John Coltrane (1926-1967) represented a culmination of this mathematical-musical tradition:
        
        **Giant Steps Revolution:**
        - Applied circle-of-fifths with unprecedented speed and precision
        - Created harmonic cycles that maximize tonal distance
        - Divided octave into equal parts (major thirds)
        - Required new improvisational techniques
        
        **Mathematical Precision:**
        - Systematic approach to harmony
        - Geometric patterns in composition
        - Integration of ancient mathematical principles with modern jazz innovation
        
        Coltrane's work demonstrates how ancient mathematical discoveries continue to generate new musical possibilities.
        """)
        
        st.subheader("🌌 Contemporary Connections")
        st.write("""
        **Modern Science & Music**
        
        Today's scientists continue exploring mathematical relationships in nature:
        
        - **Sonification:** Converting astronomical data into audible frequencies
        - **Pattern Recognition:** Finding mathematical patterns in cosmic phenomena  
        - **Quantum Harmony:** Mathematical relationships in subatomic physics
        - **Computational Music:** Algorithmic composition based on natural mathematical patterns
        
        The ancient intuition connecting mathematics, music, and cosmos continues to inspire both scientific inquiry and artistic creation.
        """)

    st.markdown("---")
    st.subheader("🔄 The Eternal Cycle")
    st.write("""
    From Pythagoras to Coltrane, the same fundamental insight recurs: **mathematical relationships create both cosmic order and musical beauty.**
    
    Whether describing planetary orbits or jazz progressions, the circle of fifths represents humanity's ongoing quest to find mathematical harmony in the complexity of existence.
    
    This application continues that tradition—using modern technology to explore ancient wisdom about the mathematical foundations of harmony.
    """)

# Enhanced footer
st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**🎼 Educational Resources**")
    st.markdown("• Interactive visualizations")
    st.markdown("• Mathematical foundations")
    st.markdown("• Practical applications")

with col2:
    st.markdown("**🌟 Learning Objectives**")
    st.markdown("• Music theory fundamentals")
    st.markdown("• Advanced harmonic concepts")
    st.markdown("• Mathematical pattern recognition")

with col3:
    st.markdown("**🔬 Interdisciplinary Synthesis**")
    st.markdown("• Mathematics meets music")
    st.markdown("• Historical philosophical concepts")
    st.markdown("• Modern computational applications")

st.markdown("---")
st.markdown("*Built by Anthropologic Research LLC - Rapid-prototyping R&D for complex technical challenges*")