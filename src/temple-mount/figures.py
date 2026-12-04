"""Figures for 'The Temple Mount in the Time of Jesus'. Used by build.py.

Every photograph is free-licensed or public domain (Wikimedia Commons), except the
AI illustrations of the outer court, which were directed by S. Harrison Knudson. Keep the
credit fields accurate if an image is swapped.
"""
C = "https://commons.wikimedia.org/wiki/File:"
PD = ("public domain", None)
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
BY2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/")
BY25 = ("CC BY 2.5", "https://creativecommons.org/licenses/by/2.5/")
BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")
BYSA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")
BYSA3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/")

FIGS = {
    "model-overview": dict(w=1600, h=919, title="The Temple Mount in the Holyland Model",
        cap="Looking west across the platform in the 1:50 model at the Israel Museum: the Royal Stoa at left, "
            "the porticoes, the raised inner courts and the sanctuary, and the Antonia Fortress at upper right.",
        by="Berthold Werner", lic=PD, src=C + "Jerusalem_Modell_BW_2.JPG"),
    "great-course": dict(w=1600, h=1067, title="The Great Course, Western Wall Tunnel",
        cap="Herodian stones of the western retaining wall, below today’s street level, on the course that holds the "
            "largest stones of the wall. A visitor gives the scale.",
        by="Bukvoed", lic=BY4, src=C + "Jerusalem-Western-Wall-Tunnels-OPBS-427.jpg"),
    "southern-steps": dict(w=1600, h=1200, title="The southern steps",
        cap="The monumental stairway that led pilgrims up to the Huldah gates in the southern wall.",
        by="Avishai Teicher (PikiWiki Israel)", lic=BY25, src=C + "PikiWiki_Israel_4050_huldas_steps.jpg"),
    "triple-gate": dict(w=1600, h=1200, title="The Triple Gate",
        cap="The blocked arches of the eastern Huldah gate. The arches visible today are later than Herod; the passage "
            "behind them climbed into the outer court.",
        by="Bachrach44", lic=PD, src=C + "Hulda_gates.jpg"),
    "robinsons-arch-1844": dict(w=1600, h=658, title="Robinson’s Arch, about 1844",
        cap="One of the earliest photographs of the springing of the arch, a daguerreotype by Joseph-Philibert "
            "Girault de Prangey, now in the Metropolitan Museum of Art.",
        by="Joseph-Philibert Girault de Prangey / The Met", lic=CC0, src=C + "Robinson%27s_Arch,_Jerusalem_-_MET_DP-13897-033.jpg"),
    "trumpeting-place": dict(w=1600, h=883, title="“To the place of trumpeting”",
        cap="Hebrew inscription from a stone that fell from the south-west corner of the platform, found in 1968. "
            "Israel Museum.",
        by="Andrey Zeigarnik", lic=BYSA2, src=C + "Trumpeting_place_Zeigarnik.jpg"),
    "wilsons-arch-1871": dict(w=1600, h=968, title="Wilson’s Arch, 1871",
        cap="Section of the arch that carried the bridge from the Upper City onto the platform, from Charles Wilson’s "
            "survey in <i>The Recovery of Jerusalem</i> (1871).",
        by="Charles Wilson", lic=PD, src=C + "Wilson%27s_Arch,_from_Charles_Wilson%27s_1871_%22Recovery_of_Jerusalem%22_publication_of_the_Ordnance_Survey_of_Jerusalem_01.jpg"),
    "outer-court-market": dict(w=1800, h=600, title="The outer court at Passover (illustration)",
        cap="An artistic illustration of the outer court in the days before Passover: money changers with their scales, "
            "dove sellers, and pens of sheep and oxen, with the Royal Stoa at left and the sanctuary rising above the "
            "inner courts at right. It is meant to convey the scale of the court and its crowds; the placement of the "
            "market is conjectural, and it is not a historical reconstruction.",
        by="Directed by S. Harrison Knudson, made with AI image tools", lic=None, src=None),
    "outer-court-empty": dict(w=1800, h=600, title="The outer court emptied (illustration)",
        cap="The same view with the court cleared: the Royal Stoa at left and the sanctuary above the inner courts at "
            "right, with the open pavement between. Shown empty, the size of the court becomes plain. "
            "An artistic illustration, not a historical reconstruction.",
        by="Directed by S. Harrison Knudson, made with AI image tools", lic=None, src=None),
    "warning-inscription": dict(w=1600, h=1200, title="The Temple warning inscription",
        cap="The complete Greek notice from the balustrade, found in 1871. Istanbul Archaeology Museums.",
        by="Yong Woo Park", lic=CC0, src=C + "Temple_Warning_Inscription_from_Jerusalem_Istanbul_Archaeology_Museums.jpg"),
    "warning-fragment": dict(w=979, h=1400, title="Fragment of a second warning notice",
        cap="A partial copy of the same notice, found in the 1930s near the Lions’ Gate of the Old City. Now in Jerusalem.",
        by="Andrey Zeigarnik", lic=BYSA2, src=C + "Jerusalem_Temple_Warning_Inscription_fragment.jpg"),
    "model-sanctuary": dict(w=924, h=1400, title="The sanctuary in the Holyland Model",
        cap="The sanctuary’s gold-plated façade above the Court of the Priests, with the Court of the Women in front.",
        by="Berthold Werner", lic=PD, src=C + "Jerusalem_Modell_BW_3.JPG"),
    "model-antonia": dict(w=1600, h=1067, title="The Antonia Fortress in the Holyland Model",
        cap="The fortress with its four towers at the north-west corner of the platform, and the northern portico.",
        by="Berthold Werner", lic=PD, src=C + "Jerusalem_Modell_BW_4.JPG"),
    "robinsons-arch": dict(w=1600, h=1067, title="Robinson’s Arch and the fallen stones",
        cap="The springing of the arch in the western wall above the Herodian street, still strewn with stones thrown "
            "down from the Temple Mount in AD 70.",
        by="Brian Jeffery Beggerly", lic=BY2, src=C + "The_remains_of_Robinson%27s_Arch_on_the_western_side_of_the_Temple_Mount.jpg"),
    "arch-of-titus": dict(w=1600, h=1062, title="The spoils of Jerusalem, Arch of Titus",
        cap="Relief on the Arch of Titus in Rome showing the Temple’s lampstand carried in the triumph after AD 70.",
        by="José Luiz", lic=BYSA3, src=C + "Spoils_from_Jerusalem_-_Arch_of_Titus_-_Rome_2008.jpg"),
}
