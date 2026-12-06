# -*- coding: utf-8 -*-

# #############################################################################
# TEST FACE AREA
# #############################################################################
# Author:         Tobias Scheuermann
# Institution:    Chair of Automatic Control
#                 Department of Mechanical Engineering
#                 Technical University of Munich (TUM)
# E-Mail:         tobias.scheuermann@tum.de

"""
Testing face area calculations in k-Cells.

"""

# =============================================================================
#    IMPORTS
# =============================================================================

# ------------------------------------------------------------------------
#    Standard Libraries
# ------------------------------------------------------------------------
import logging

# ------------------------------------------------------------------------
#    Third-Party Libraries
# ------------------------------------------------------------------------

# ------------------------------------------------------------------------
#    Local Libraries
# ------------------------------------------------------------------------

#    k-Cells
# -------------------------------------------------------------------
from pyCellFoamCore.k_cells.node.node import Node
from pyCellFoamCore.k_cells.node.node import NodePlotly
from pyCellFoamCore.k_cells.edge.edge import Edge
from pyCellFoamCore.k_cells.edge.baseEdge import EdgePlotly
from pyCellFoamCore.k_cells.face.face import Face
from pyCellFoamCore.k_cells.face.baseFace import FacePlotly


#    Complex
# -------------------------------------------------------------------

#    Grids
# -------------------------------------------------------------------

#    Bounding Box
# -------------------------------------------------------------------

#    Tools
# -------------------------------------------------------------------
from pyCellFoamCore.tools.logging_formatter import set_logging_format

# =============================================================================
#    LOGGING
# =============================================================================

_log = logging.getLogger(__name__)
_log.setLevel(logging.INFO)



# =============================================================================
#    TESTING
# =============================================================================

if __name__ == "__main__":

    set_logging_format(logging.DEBUG)

    # --------------------------------------------------------------------
    #    Create sample data
    # --------------------------------------------------------------------

    n0 = Node(-1, 1, 0)
    n1 = Node(1, 1, 0)
    n2 = Node(0, 0, 0)
    n3 = Node(1, -1, 0)
    n4 = Node(-1, -1, 0)

    n5 = Node(-1, -2, 0)
    n6 = Node(1, -2, 0)
    n7 = Node(2, -3, 0)
    n8 = Node(1, -4, 0)
    n9 = Node(-1, -4, 0)

    nodes = [n0, n1, n2, n3, n4, n5, n6, n7, n8, n9]

    e0 = Edge(n0, n1)
    e1 = Edge(n1, n2)
    e2 = Edge(n2, n3)
    e3 = Edge(n3, n4)
    e4 = Edge(n4, n0)

    e5 = Edge(n5, n6)
    e6 = Edge(n6, n7)
    e7 = Edge(n7, n8)
    e8 = Edge(n8, n9)
    e9 = Edge(n9, n5)

    edges = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9]

    # f0 = Face([e0, e1, e2, e3, e4])
    f0 = Face([e1, e2, e3, e4, e0])
    f1 = Face([e5, e6, e7, e8, e9])

    faces = [f0, f1]

    for f in faces:
        _log.critical("Face: %s - area = %s", f, f.area[1])

    # --------------------------------------------------------------------
    #    Plotting
    # --------------------------------------------------------------------

    # Choose plotting method. Possible choices: pyplot, VTK, TikZ, plotly, None
    PLOTTING_METHOD = "plotly"

    match PLOTTING_METHOD:
        case "pyplot":
            _log.info("Plotting with pyplot selected.")
            _log.warning("Not implemented yet.")

        case "VTK":
            _log.info("Plotting with VTK selected.")
            _log.warning("Not implemented yet.")

        case "TikZ":
            _log.info("Plotting with TikZ selected.")
            _log.warning("Not implemented yet.")

        case "plotly":
            _log.info("Plotting with plotly selected.")
            np = NodePlotly(nodes)
            ep = EdgePlotly(edges)
            fp = FacePlotly(faces)
            fig = np.plot_nodes_plotly()
            fig = ep.plot_edges_plotly(fig, cone_size=0.1)
            fig = fp.plot_faces_plotly(fig, show_normal_vec=False)
            fig.show()

        case "None":
            _log.info("No plotting selected.")

        case _:
            _log.error(
                "Unknown plotting '%s' method selected.",
                PLOTTING_METHOD,
            )
