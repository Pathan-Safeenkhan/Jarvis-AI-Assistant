# musicLibrary.py

music = {
    # Seed song & full radio mix
    "king": "https://www.youtube.com/watch?v=cKD_Imgjcz8",  # KING: They Call Him King (Audio)
    "mix": "https://www.youtube.com/watch?v=cKD_Imgjcz8&list=RDcKD_Imgjcz8&start_radio=1",  # Full YouTube Mix

    # 1–10
    "vaari": "https://www.youtube.com/watch?v=GG1_DsScm6U",  # 1. VAARI JAAVAN (Full Video) - Dhurandhar The Revenge
    "jumpstyle": "https://www.youtube.com/watch?v=qVuwUR5_FsE",  # 2. HEAVENLY JUMPSTYLE (Slowed) - SUKA.
    "massa": "https://www.youtube.com/watch?v=O5k3Dz1HOWc",  # 3. PEDDI: Massa Massa (Lyrical Video) - Hindi
    "voce": "https://www.youtube.com/watch?v=e7eVag0MY7s",  # 4. HWUNGII - VOCE NA MIRA (Slowed + Reverb)
    "dhurandhar": "https://www.youtube.com/watch?v=1a5nyrMtRsk",  # 5. Dhurandhar - Title Track
    "ezio": "https://www.youtube.com/watch?v=FSVHx23ByhM",  # 6. Assassin's Creed 2 OST - Ezio's Family
    "jawan": "https://www.youtube.com/watch?v=DYrbOje2eX8",  # 7. Jawan Prevue Theme - Anirudh Ravichander
    "luz": "https://www.youtube.com/watch?v=UIuBtl4rz0E",  # 8. bxkq - LUZ ROJA - Slowed (Official Audio)
    "aari": "https://www.youtube.com/watch?v=dESIGVxSSCE",  # 9. Dhurandhar The Revenge - AARI AARI
    "kaleo": "https://www.youtube.com/watch?v=0-7IHOXkiV8",  # 10. KALEO - Way Down We Go

    # 11–20
    "peddi": "https://www.youtube.com/watch?v=16QYmaNJ8u8",  # 11. Peddi - The Next Game BGM
    "kingtheme": "https://www.youtube.com/watch?v=Z4B68Cmpcg8",  # 12. They Call Him KING - King Theme
    "batidao": "https://www.youtube.com/watch?v=jW8MgE4X6AM",  # 13. No batidao (ultra slowed/extended) - Zxkai, slxughter
    "devil": "https://www.youtube.com/watch?v=KEB5SMkmS_g",  # 14. Devil "Yaar Naa Miley" (Lyrics) - Kick
    "skillet": "https://www.youtube.com/watch?v=yD0bEMqxYbM",  # 15. Skillet - Finish Line [Official Audio]
    "conoci": "https://www.youtube.com/watch?v=MeamyO9UxPk",  # 16. bxkq, PXLWYSE - TE CONOCI - Super Slowed
    "dheela": "https://www.youtube.com/watch?v=inyoP885sdk",  # 17. Character Dheela With Lyrics - Ready
    "tiki": "https://www.youtube.com/watch?v=pUuUXstMviU",  # 18. QMIIR - TIKI TIKI (Slowed + Reverb)
    "vocetiktok": "https://www.youtube.com/watch?v=UEErFXdxUNg",  # 19. Voce na mira (ultra slowed/tiktok vers.) - FX KILLER
    "naal": "https://www.youtube.com/watch?v=TFTnJzWRTJ8",  # 20. Naal Nachna (From "Dhurandhar")

    # 21–30
    "kalashnikov": "https://www.youtube.com/watch?v=DsLB6D2r7aw",  # 21. Kalashnikov | KGF Chapter 2 BGM
    "jalebi": "https://www.youtube.com/watch?v=zC3UbTf4qrM",  # 22. Afghan Jalebi (Ya Baba) - Phantom
    "ganapath": "https://www.youtube.com/watch?v=qhg7QXSXxeY",  # 23. Hum Aaye Hain - Ganapath
    "jawanenglish": "https://www.youtube.com/watch?v=mUm4m07GXZ0",  # 24. JAWAN TITLE THEME BGM English Version
    "karvaan": "https://www.youtube.com/watch?v=3AYEIes83I8",  # 25. Ishq Jalakar - Karvaan - Dhurandhar
    "radhe": "https://www.youtube.com/watch?v=jA3XkD8k8-A",  # 26. Radhe Title Track
    "qayamat": "https://www.youtube.com/watch?v=s06y3qa3fEQ",  # 27. Qayamat - Housefull 5
    "fighter": "https://www.youtube.com/watch?v=e5Bj4Pf86sc",  # 28. FIGHTER: Sher Khul Gaye (Audio)
    "arcade": "https://www.youtube.com/watch?v=Qau6mObfSGM",  # 29. Arcade - Duncan Laurence
    "passo": "https://www.youtube.com/watch?v=P23X_b2TEoA",  # 30. passo bem solto - atlxs (slowed to perfection)

    # 31–40
    "zinda": "https://www.youtube.com/watch?v=ew1oelY5UY8",  # 31. Zinda Song (Lyrical) - Bharat
    "qin": "https://www.youtube.com/watch?v=NwOI94ReTTM",  # 32. Heavenly JumpStyle (Slowed Reverb) | Qin Shi Huang
    "dracula": "https://www.youtube.com/watch?v=HWyzKmXquJk",  # 33. Tame Impala - Dracula (Lyrics)
    "shararat": "https://www.youtube.com/watch?v=v5jVX0QYwQo",  # 34. Shararat - 8K Video | Dhurandhar
    "jaan": "https://www.youtube.com/watch?v=TkLkStcQ0o4",  # 35. Jaan Se Guzarte Hain (Audio) - Dhurandhar The Revenge
    "matushka": "https://www.youtube.com/watch?v=mzeceRI-Zqo",  # 36. Matushka Ultrafunk (Slowed/Best Part) - HanEditx
    "balma": "https://www.youtube.com/watch?v=gMOT0ffBzRs",  # 37. Balma Song - Khiladi 786
    "mashup": "https://www.youtube.com/watch?v=Jf6_O8NmZ08",  # 38. Dhurandhar - The Mega Mix Mashup
    "sultan": "https://www.youtube.com/watch?v=abiL84EAWSY",  # 39. Sultan Title Song
    "tajdar": "https://www.youtube.com/watch?v=wmPQZp2ghDk",  # 40. Tajdar E Haram - Satyameva Jayate (unofficial upload)

    # 41–50
    "sigilo": "https://www.youtube.com/watch?v=P_kbD_TXPBw",  # 41. FUNK SIGILO (ULTRA SLOWED) - h6itam
    "gali": "https://www.youtube.com/watch?v=1BVgpX4w0Wk",  # 42. Gali Gali Full Video Song - KGF
    "sadi": "https://www.youtube.com/watch?v=cU3IO6Am65o",  # 43. Sadi Gali Full Song - Nautanki Saala
    "taang": "https://www.youtube.com/watch?v=rohyOGXD0Ug",  # 44. Taang Uthake - Housefull 3
    "khair": "https://www.youtube.com/watch?v=mQHKne-n8yA",  # 45. Teri Khair Mangdi (Lyrical) - Baar Baar Dekho
    "salaar": "https://www.youtube.com/watch?v=fN15QlUEvnU",  # 46. Salaar Climax / Shouryanga Parvam BGM
    "nsync": "https://www.youtube.com/watch?v=lBp7Vpq3cNE",  # 47. *NSYNC - Bye Bye Bye (lyrics) | Deadpool 3
    "saaho": "https://www.youtube.com/watch?v=DtHrD-FOuaM",  # 48. Bang Bang - SAAHO BGM [Extended Version]
    "alquimia": "https://www.youtube.com/watch?v=wFUAYxi9zpo",  # 49. MONTAGEM ALQUIMIA (SLOWED) - h6itam
    "tattoo": "https://www.youtube.com/watch?v=xsr9jp7x6Bk",  # 50. Salaar BGM - The Tatoo (Hombale Films)
}