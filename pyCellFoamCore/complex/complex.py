# -*- coding: utf-8 -*-
# #############################################################################
# COMPLEX
# #############################################################################
# Author:         Tobias Scheuermann
# Institution:    Chair of Automatic Control
#                 Department of Mechanical Engineering
#                 Technical University of Munich (TUM)
# E-Mail:         tobias.scheuermann@tum.de
# Created on:     Wed Oct 30 15:35:04 2019

"""
Base class for complexes in pyCellFoamCore.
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
import numpy as np

# ------------------------------------------------------------------------
#    Local Libraries
# ------------------------------------------------------------------------

#    k-Cells
# -------------------------------------------------------------------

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
#    CLASS COMPLEX
# =============================================================================


class Complex:
    '''
    This is the explanation of this class.

    '''

    # ------------------------------------------------------------------------
    #    Slots
    # ------------------------------------------------------------------------
    __slots__ = ()

    # ------------------------------------------------------------------------
    #    Initialization
    # ------------------------------------------------------------------------
    def __init__(self):
        '''

        '''

        self.set_up()

    # ------------------------------------------------------------------------
    #    Properties
    # ------------------------------------------------------------------------

    #  Use Category
    # --------------------------------------------------------------------
    def __get_use_category(self):
        _log.warning("Using standard value for 'useCategory'.")
        return 1
    use_category = property(__get_use_category)
    '''

    '''

    # Changed Numbering
    # --------------------------------------------------------------------
    def __get_changed_numbering(self):
        _log.info("Using standard value for 'changed_numbering'.")
        return True
    changed_numbering = property(__get_changed_numbering)
    '''

    '''

    # ------------------------------------------------------------------------
    #    Methods
    # ------------------------------------------------------------------------

    # Min
    # --------------------------------------------------------------------
    def my_min(self, iteratable):
        '''
        Returns -1 if the given list is empty, otherwise the minimal entry of
        the list.

        :param iteratable: A list with sortabable elements

        '''
        if len(iteratable) == 0:
            return -1
        else:
            return min(iteratable)

    # Max
    # --------------------------------------------------------------------
    def my_max(self, iteratable):
        '''
        Returns 1 if the given list is empty, otherwise the maximal entry of
        the list.

        :param iteratable: A list with sortabable elements

        '''
        if len(iteratable) == 0:
            return 1
        else:
            return max(iteratable)

    # Set Up
    # --------------------------------------------------------------------
    def set_up(self):
        """
        Set up the complex. This method can be overridden in child
        classes to perform any necessary initialization.
        """
        _log.info('Called "Set Up" in Complex class')

    # Add To List
    # --------------------------------------------------------------------
    def add_to_list(self, cell, list_of_cells):
        """
        Add a k-cell to a list, if it is not in there yet
        """
        if cell in list_of_cells:
            _log.error(
                "Cannot add %s because it is already in the list",
                cell,
            )
        else:
            list_of_cells.append(cell)

    # Pick Category
    # --------------------------------------------------------------------
    def pick_category(self, opt1, opt2):
        """
        Pick the category according to the current choice of useCategory
        """
        if self.changed_numbering:
            self.renumber()
        if self.use_category == 1:
            return opt1
        elif self.use_category == 2:
            return opt2
        else:
            _log.error(
                "useCategory is set to %s - only 1 and 2 is allowed",
                self.use_category,
            )
            return None

    # Renumber
    # --------------------------------------------------------------------
    def renumber(self):
        """
        This function should be implemented in child classes.

        """
        _log.warning('Renumbering is not implemented')

    # Renumber List
    # --------------------------------------------------------------------
    def renumber_list(self, my_list):
        """
        Renumber the elements in the given list by assigning sequential
        numbers.
        """
        for (i, c) in enumerate(my_list):
            c.num = i

    # Calc Incidence 1
    # --------------------------------------------------------------------
    def calc_incidence_1(self, nodes, edges):
        """
        Calculate the incidence matrix between nodes and edges.

        Parameters
        ----------
        nodes : list
            List of nodes.
        edges : list
            List of edges.

        Returns
        -------
        incidence_matrix : np.ndarray
            Incidence matrix of shape (len(nodes), len(edges)).
        """
        dim1 = len(nodes)
        dim2 = len(edges)
        incidence_matrix = np.zeros((dim1, dim2))
        for e in edges:
            if e.startNode in nodes:
                entry1 = e.startNode.num
                entry2 = e.num
                if entry1 < dim1 and entry2 < dim2:
                    incidence_matrix[entry1, entry2] = -1
                else:
                    _log.error(
                        "Cannot assign value [%s, %s] "
                        "in matrix of dimension (%s, %s)",
                        entry1, entry2, dim1, dim2
                    )
            if e.endNode in nodes:
                entry1 = e.endNode.num
                entry2 = e.num
                if entry1 < dim1 and entry2 < dim2:
                    incidence_matrix[entry1, entry2] = 1
                else:
                    _log.error(
                        "Cannot assign value [%s, %s] "
                        "in matrix of dimension (%s, %s)",
                        entry1, entry2, dim1, dim2
                    )
        return incidence_matrix

    # Calc Incidence 2
    # --------------------------------------------------------------------
    def calc_incidence_2(self, edges, faces):
        """
        Calculate the incidence matrix between edges and faces.

        Parameters
        ----------
        edges : list
            List of edges.
        faces : list
            List of faces.

        Returns
        -------
        incidence_matrix : np.ndarray
            Incidence matrix of shape (len(edges), len(faces)).
        """
        dim1 = len(edges)
        dim2 = len(faces)
        incidence_matrix = np.zeros((dim1, dim2))
        for f in faces:
            for e in f.edges:
                if e in edges:
                    entry1 = e.num
                    entry2 = f.num
                    if entry1 < dim1 and entry2 < dim2:
                        incidence_matrix[entry1, entry2] = 1
                    else:
                        _log.error(
                            "Cannot assign value [%s, %s] "
                            "in matrix of dimension (%s, %s)",
                            entry1, entry2, dim1, dim2
                        )
                elif -e in edges:
                    entry1 = e.num
                    entry2 = f.num
                    if entry1 < dim1 and entry2 < dim2:
                        incidence_matrix[entry1, entry2] = -1
                    else:
                        _log.error(
                            "Cannot assign value [%s, %s] "
                            "in matrix of dimension (%s, %s)",
                            entry1, entry2, dim1, dim2
                        )
        return incidence_matrix

    # Calc Incidence 3
    # --------------------------------------------------------------------
    def calc_incidence_3(self, faces, volumes):
        """
        Calculate the incidence matrix between faces and volumes.

        Parameters
        ----------
        faces : list
            List of faces.
        volumes : list
            List of volumes.

        Returns
        -------
        incidence_matrix : np.ndarray
            Incidence matrix of shape (len(faces), len(volumes)).
        """
        dim1 = len(faces)
        dim2 = len(volumes)
        incidence_matrix = np.zeros((dim1, dim2))
        for v in volumes:
            for f in v.faces:
                if f in faces:
                    entry1 = f.num
                    entry2 = v.num
                    if entry1 < dim1 and entry2 < dim2:
                        incidence_matrix[entry1, entry2] = 1
                    else:
                        _log.error(
                            "Cannot assign value [%s, %s] "
                            "in matrix of dimension (%s, %s)",
                            entry1, entry2, dim1, dim2
                        )
                elif -f in faces:
                    entry1 = f.num
                    entry2 = v.num
                    if entry1 < dim1 and entry2 < dim2:
                        incidence_matrix[entry1, entry2] = -1
                    else:
                        _log.error(
                            "Cannot assign value [%s, %s] "
                            "in matrix of dimension (%s, %s)",
                            entry1, entry2, dim1, dim2
                        )
        return incidence_matrix

    # Check Incidence Matrix Equal
    # --------------------------------------------------------------------
    def check_incidence_matrix_equal(
            self,
            matrix1,
            matrix2,
            description1=None,
            description2=None,
            do_prints=True,
    ):
        """
        Check if two incidence matrices are equal up to a transpose.

        Parameters
        ----------
        matrix1 : np.ndarray
            First incidence matrix.
        matrix2 : np.ndarray
            Second incidence matrix.
        description1 : str, optional
            Description of the first matrix.
        description2 : str, optional
            Description of the second matrix.
        do_prints : bool, optional
            Whether to print the check results.

        Returns
        -------
        bool
            True if the matrices are equal up to a transpose, False otherwise.

        """
        if do_prints:
            if all([d is not None for d in [description1, description2]]):
                _log.info(
                    "Check %s = %s^T ... ",
                    description1,
                    description2,
                )

        try:
            if (matrix1-matrix2.transpose()).any():
                if do_prints:
                    _log.error(
                        "Check failed: %s != %s^T", description1, description2,
                    )
                return False
            else:
                if do_prints:
                    _log.info(
                        "Check passed: %s = %s^T", description1, description2
                    )
                return True

        except ValueError as e:
            _log.error('Error occured: %s', e)

    # Check Incidence Matrix Zero
    # --------------------------------------------------------------------
    def check_incidence_matrix_zero(
        self,
        matrix,
        description=None,
        do_prints=True,
    ):
        """
        Check if an incidence matrix is zero.

        Parameters
        ----------
        matrix : np.ndarray
            Incidence matrix to check.
        description : str, optional
            Description of the matrix.
        do_prints : bool, optional
            Whether to print the check results.

        Returns
        -------
        bool
            True if the matrix is zero, False otherwise.
        """
        if do_prints:
            if description is not None:
                _log.info("Check %s = 0 ... ", description)

        try:
            if (matrix).any():
                if do_prints:
                    _log.error("Check failed: %s != 0", description)
                return False
            else:
                if do_prints:
                    _log.info("Check passed: %s = 0", description)
                return True

        except ValueError as e:
            _log.error("Error occured: %s", e)

    # Print Headline
    # --------------------------------------------------------------------
    def print_headline(
        self,
        text,
        my_print,
        symbol='#',
    ):
        """
        Print a headline with a specified symbol.

        Parameters
        ----------
        text : str
            The headline text.
        my_print : callable
            The print function to use.
        symbol : str, optional
            The symbol to use for the headline border. Default is '#'.

        """
        my_print(symbol*(len(text)+4))
        my_print(symbol + ' ' + text + ' ' + symbol)
        my_print(symbol*(len(text)+4))


# =============================================================================
#    TESTING
# =============================================================================

if __name__ == "__main__":

    set_logging_format(logging.DEBUG)

    # --------------------------------------------------------------------
    #    Create sample data
    # --------------------------------------------------------------------

    complex_1 = Complex()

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
            _log.warning("Not implemented yet.")

        case "None":
            _log.info("No plotting selected.")

        case _:
            _log.error(
                "Unknown plotting '%s' method selected.",
                PLOTTING_METHOD,
            )
