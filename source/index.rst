.. MaMMoS documentation master file, created by
   sphinx-quickstart on Mon Oct  2 09:55:58 2023.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

**Ma**\gnetic **M**\ultiscale **Mo**\delling **S**\uite
=======================================================

.. toctree::
   :hidden:
   :maxdepth: 1

   Home <self>
   objectives
   who-we-are
   events
   materials/index
   resources
   units
   open-positions
   related-eu-projects


What is MaMMoS about?
---------------------

Magnetic materials are essential for many applications in energy, information, and communication technologies.
However, the complex phenomena at different length and time scales often limit the development of new magnetic
materials and devices. The goal of this project is to develop a magnetic multiscale modeling suite that will
allow the design and optimisation of magnetic materials and devices based on multiscale modelling,
characterisation, and numerical optimisation.

.. .. image:: _static/sectors.png
..     :width: 600

What can you do with MaMMoS?
------------------------------

MaMMoS connects experiments, simulations and AI across magnetic length scales.
Its Python tools make modelling, characterisation and optimisation interoperable.
**Focus:** resource-efficient permanent magnets and high-performance magnetic sensors.

Find the MaMMoS tools and workflows that best match what you want to do.

.. grid:: 1 2 3 3
    :gutter: 4

    .. grid-item-card:: `Explore a magnetic material <https://mammos-project.github.io/mammos/demonstrator/spindynamics-temperature-dependent-parameters.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/magnetic_material.png
         :alt: Explore a magnetic material
         :target: https://mammos-project.github.io/mammos/demonstrator/spindynamics-temperature-dependent-parameters.html
         :class: mammos-card-image
         :width: 100%

        *"I know the composition/crystal structure. What magnetic properties can I obtain?"*

        +++

        `mammos-dft <https://mammos-project.github.io/mammos/examples/mammos-dft/index.html>`_
        →
        `mammos-spindynamics <https://mammos-project.github.io/mammos/examples/mammos-spindynamics/index.html>`_
        /
        `UppASD <https://github.com/UppASD/UppASD>`_
        →
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_

        **Supporting tool:**
        `mammos-entity <https://mammos-project.github.io/mammos/examples/mammos-entity/index.html>`_

    .. grid-item-card:: `Hard magnet material exploration <https://mammos-project.github.io/mammos/demonstrator/hard-magnet-material-exploration.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/permanent_magnet.png
         :alt: Hard magnet material exploration
         :target: https://mammos-project.github.io/mammos/demonstrator/hard-magnet-material-exploration.html
         :class: mammos-card-image
         :width: 100%

        *"How do hard-magnet properties such as coercivity change with material and temperature?"*

        +++

        `mammos-dft <https://mammos-project.github.io/mammos/examples/mammos-dft/index.html>`_
        →
        `mammos-spindynamics <https://mammos-project.github.io/mammos/examples/mammos-spindynamics/index.html>`_
        →
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_
        →
        `mammos-mumag <https://mammos-project.github.io/mammos/examples/mammos-mumag/index.html>`_
        →
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_

        **Prerequisites:**
        `mammos-units <https://mammos-project.github.io/mammos/examples/mammos-units/index.html>`_
        ·
        `mammos-entity <https://mammos-project.github.io/mammos/examples/mammos-entity/index.html>`_

    .. grid-item-card:: `Analyse experimental data <https://mammos-project.github.io/magmeas/notebooks/getting_started.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/experimental_data.png
         :alt: Analyse experimental data
         :target: https://mammos-project.github.io/magmeas/notebooks/getting_started.html
         :class: mammos-card-image
         :width: 100%

        *"I have VSM/SEM/HDF5 data. How do I extract magnetic/material parameters?"*

        +++

        `magmeas <https://github.com/MaMMoS-project/magmeas>`_,
        `sem_io <https://github.com/MaMMoS-project/sem_io>`_,
        `Advanced_Data_Visualization <https://github.com/MaMMoS-project/Advanced_Data_Visualization>`_,
        `DaHU <https://github.com/MaMMoS-project/DaHU>`_,
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_

    .. grid-item-card:: `Sensor shape optimization workflow <https://mammos-project.github.io/mammos/demonstrator/sensor.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/sensor.png
         :alt: Sensor shape optimization workflow
         :target: https://mammos-project.github.io/mammos/demonstrator/sensor.html
         :class: mammos-card-image
         :width: 100%

        *"How can the shape of a magnetic sensor element be optimized to maximize its linear response range?"*

        +++

        `mammos-spindynamics <https://mammos-project.github.io/mammos/examples/mammos-spindynamics/index.html>`_
        →
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_
        →
        `Ubermag <https://ubermag.github.io/>`_ / OOMMF
        →
        `mammos-analysis <https://mammos-project.github.io/mammos/examples/mammos-analysis/index.html>`_
        →
        `Bayesian optimization <https://github.com/bayesian-optimization/BayesianOptimization>`_

        **Prerequisites:**
        `mammos-units <https://mammos-project.github.io/mammos/examples/mammos-units/index.html>`_
        ·
        `mammos-entity <https://mammos-project.github.io/mammos/examples/mammos-entity/index.html>`_

    .. grid-item-card:: `Connect data and models <https://mammos-project.github.io/mammos/examples/mammos-entity/quickstart.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/interoperability.png
         :alt: Connect data and models
         :target: https://mammos-project.github.io/mammos/examples/mammos-entity/quickstart.html
         :class: mammos-card-image
         :width: 100%

        *"How do I make my data interoperable between methods/scales?"*

        +++

        `mammos-entity <https://mammos-project.github.io/mammos/examples/mammos-entity/index.html>`_,
        `mammos-units <https://mammos-project.github.io/mammos/examples/mammos-units/index.html>`_,
        `MagMO <https://github.com/MaMMoS-project/MagneticMaterialsOntology>`_,
        `mochada_kit <https://github.com/MaMMoS-project/mochada_kit>`_,
        `NOMAD tools <https://github.com/MaMMoS-project/nomad>`_


    .. grid-item-card:: `Run a complete MaMMoS workflow <https://mammos-project.github.io/mammos/demonstrator/index.html>`_
        :text-align: center
        :class-card: mammos-usecase-card

        .. image:: /_static/workflow.png
         :alt: Run a complete MaMMoS workflow
         :target: https://mammos-project.github.io/mammos/demonstrator/index.html
         :class: mammos-card-image
         :width: 100%

        *"Show me an end-to-end example."*

        +++

        `MaMMoS Demonstrator <https://mammos-project.github.io/mammos/demonstrator/index.html>`_
        /
        `Jupyter notebooks <https://github.com/MaMMoS-project/mammos>`_

MaMMoS Framework Software
-------------------------

The MaMMoS framework provides software components for magnetic multiscale
modeling.

The `MaMMoS demonstrator
<https://mammos-project.github.io/mammos/demonstrator/>`__ contains end-to-end
workflows combining functionality of multiple of the MaMMoS framework
components. Each workflow is provided as a Jupyter notebook, which can be
browsed as static HTML on the demonstrator webpages, executed in the cloud, or
downloaded for local execution with more powerful hardware. Further details can
be found on the demonstrator page.

The following table provides a short overview of the individual framework
components and contains links to the individual repositories and the
documentation:

.. list-table::
   :header-rows: 1

   * - Package repository
     - Summary
   * - `mammos <https://github.com/mammos-project/mammos>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Meta package to install the full MaMMoS simulation suite.
   * - `mammos-ai <https://github.com/mammos-project/mammos-ai>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Pre-trained AI models.
   * - `mammos-analysis <https://github.com/mammos-project/mammos-analysis>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     -  Post-processing (hysteresis loop, kuzmin, ...).
   * - `mammos-dft <https://github.com/mammos-project/mammos-dft>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - DFT-based magnetic material properties.
   * - `mammos-entity <https://github.com/mammos-project/mammos-entity>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Entity (Quantity and EMMO ontology label).
   * - `mammos-mumag <https://github.com/mammos-project/mammos-mumag>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Finite-element micromagnetic simulations (hysteresis).
   * - `mammos-spindynamics <https://github.com/mammos-project/mammos-spindynamics>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Spindynamics-based magnetic material properties.
   * - `mammos-units <https://github.com/mammos-project/mammos-units>`__
       (`documentation <https://mammos-project.github.io/mammos>`__)
     - Quantities (values with units).

Magnetic materials domain ontology
----------------------------------

As part of the MaMMoS project an EMMO-based
`domain ontology for magnetic materials (MagMO) <https://emmo-repo.github.io/domain-magnetic-materials/>`__
was created. The development takes place in https://github.com/emmo-repo/domain-magnetic-materials.

The ontology, its development methodology and its role in enabling FAIR magnetic materials data are described in:
W\. Hortschitz *et al.*, “A Community-Developed Domain Ontology for Magnetic Materials,” *arXiv preprint*, 2026, doi: `10.48550/arXiv.2609.11464 <https://doi.org/10.48550/arXiv.2609.11464>`__.

The `mammos-entity <https://github.com/mammos-project/mammos-entity>`__ Python package provides a convenient way of annotating raw data with metadata supplied by the ontology (EMMO and MagMO), e.g. by writing metadata-enriched files.

Additional Tools
----------------

The following tools have been created through or supported by the MaMMoS
project. For each, please follow the link for installation instructions and
documentation:

.. list-table::
   :header-rows: 1

   * - Package repository
     - Summary
   * - `mochada_kit <https://github.com/MaMMoS-project/mochada_kit>`__
       (`documentation <https://mammos-project.github.io/mochada_kit/user/index.html>`__)
     - Workflow diagram builder
   * - `sem_io <https://github.com/MaMMoS-project/sem_io>`__
       (`documentation <https://github.com/MaMMoS-project/sem_io/blob/main/README.md>`__)
     - Metadata extraction from SEM images
   * - `DaHU <https://github.com/MaMMoS-project/DaHU>`__
       (`documentation <https://github.com/MaMMoS-project/DaHU/blob/main/README.md>`__)
     - Data analysis dashboard for specific instruments at Institut Néel
   * - `Advanced_Data_Visualization <https://github.com/MaMMoS-project/Advanced_Data_Visualization>`__
       (`documentation <https://github.com/MaMMoS-project/Advanced_Data_Visualization/blob/main/readme.md>`__)
     - Data tools to read and write HDF5 files at Institute Néel
   * - `nomad <https://github.com/MaMMoS-project/nomad>`__
       (`documentation <https://github.com/MaMMoS-project/nomad/blob/main/README.md>`__)
     - Tools for uploading data to Nomad
   * - `magmeas <https://github.com/MaMMoS-project/magmeas>`__
       (`documentation <https://mammos-project.github.io/magmeas>`__)
     - Python package to import magnetometry data and calculate extrinsic magnetic properties


Further information
-------------------

:email:`thomas.schrefl@donau-uni.ac.at`

Project: 101135546 — MaMMoS

`HORIZON-CL4-2023-DIGITAL-EMERGING-01 <https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/topic-details/horizon-cl4-2023-digital-emerging-01-12;callCode=null;freeTextSearchKeyword=2023-DIGITAL-EMERGING-01;matchWholeText=true;typeCodes=1>`_

Disclaimer
----------

Funded by the European Union. Views and opinions expressed are however those of the author(s) only and do not
necessarily reflect those of the European Union or European Health and Digital Executive Agency (HADEA). Neither
the European Union nor the granting authority can be held responsible for them.

Acknowledgments
---------------

.. figure:: _static/zulip-icon-128x128.png
   :align: left
   :scale: 50%
   :target: https://zulip.com/

Project MaMMoS is sponsored by `Zulip <https://zulip.com>`__. `Zulip <https://zulip.com>`__ is an organised team chat app designed for efficient communication, and used for project communication and software development within MaMMoS.

Publications
------------

H\. Fangohr *et al.*, “Towards a MAgnetic Multiscale MOdelling Suite (MaMMoS),” *IEEE Transactions on Magnetics*, pp. 1–1, 2026, doi: `10.1109/TMAG.2026.3689962 <https://doi.org/10.1109/TMAG.2026.3689962>`__.

W\. Rigaut *et al.*, “An Experimental High-Throughput Approach for the Screening of Hard Magnet Materials,” *Advanced Engineering Materials*, vol. 28, no. 14, Art. no. e70884, 2026, doi: `10.1002/adem.70884 <https://doi.org/10.1002/adem.70884>`__.

A\. Vishina *et al.*, “New insights into the magnetism of DyCo\ :sub:`5`\,” *Acta Materialia*, vol. 312, Art. no. 122223, 2026, doi: `10.1016/j.actamat.2026.122223 <https://doi.org/10.1016/j.actamat.2026.122223>`__.

M\. P\. Adams *et al.*, “Angular anisotropy landscape of vortex ensembles in polarized small-angle neutron scattering,” *Physical Review Research*, vol. 8, Art. no. 023328, 2026, doi: `10.1103/1sl5-s875 <https://doi.org/10.1103/1sl5-s875>`__.

M\. P\. Adams *et al.*, “Reduced vortex descriptors linking polycrystallinity in magnetic nanoparticles with polarized magnetic small-angle neutron scattering,” *Physical Review Research*, vol. 8, Art. no. 043133, 2026, doi: `10.1103/mhfg-6sjm <https://doi.org/10.1103/mhfg-6sjm>`__.

K\. Zulfiqar *et al.*, “Eigenmodes of synthetic antiferromagnetic skyrmions,” *Scientific Reports*, vol. 16, Art. no. 35761, 2026, doi: `10.1038/s41598-026-77531-4 <https://doi.org/10.1038/s41598-026-77531-4>`__.

S\. J\. R\. Holt *et al.*, “Beyond Stoner–Wohlfarth: Machine-Learning Models and Symbolic Regression of Hard-Magnet Properties,” *arXiv preprint*, 2026, doi: `10.48550/arXiv.2607.29249 <https://doi.org/10.48550/arXiv.2607.29249>`__.

W\. Hortschitz *et al.*, “A Community-Developed Domain Ontology for Magnetic Materials,” *arXiv preprint*, 2026, doi: `10.48550/arXiv.2609.11464 <https://doi.org/10.48550/arXiv.2609.11464>`__.

M\. P\. Adams, “SO(3)-Covariant Formulation and Identifiability Limits in Powder-Averaged Magnetic Small-Angle Neutron Scattering,” *arXiv preprint*, 2026, doi: `10.48550/arXiv.2612.02265 <https://doi.org/10.48550/arXiv.2612.02265>`__.

C\. Abert *et al.*, “NeuralMag: an open-source nodal finite-difference code for inverse micromagnetics,” *npj Computational Materials*, vol. 11, Art. no. 193, 2025, doi: `10.1038/s41524-025-01688-1 <https://doi.org/10.1038/s41524-025-01688-1>`__.

S\. J\. R\. Holt *et al.*, “Virtual experiments in computational magnetism with mag2exp,” *npj Computational Materials*, vol. 11, Art. no. 201, 2025, doi: `10.1038/s41524-025-01686-3 <https://doi.org/10.1038/s41524-025-01686-3>`__.

A\. Vishina *et al.*, “MFe\ :sub:`6`\X\ :sub:`4`\ system (M = Mg, Sc, Zr; X = Al, Si, P, Ga, Ge, In, Sn, Sb) as possible ‘gap’ magnets,” *Science and Technology of Advanced Materials*, vol. 26, no. 1, Art. no. 2527024, 2025, doi: `10.1080/14686996.2025.2527024 <https://doi.org/10.1080/14686996.2025.2527024>`__.

S\. J\. R\. Holt *et al.*, “Discretization Anisotropy in Finite Difference Micromagnetic Simulations,” *IEEE Transactions on Magnetics*, vol. 61, no. 11, pp. 1–5, 2025, doi: `10.1109/TMAG.2025.3604525 <https://doi.org/10.1109/TMAG.2025.3604525>`__.

Webinars and Tutorials
----------------------

Explore MaMMoS tools and methods through recorded webinars, lectures
and hands-on tutorials. These resources provide practical guidance on
scientific workflows, reproducible software environments, data
interoperability and the use of ontologies in scientific research.

MaMMoS Webinar Series
~~~~~~~~~~~~~~~~~~~~~

The MaMMoS webinar series, organised in collaboration with the
European Materials Modelling Council (EMMC), introduces selected
tools and methods developed and used within the project.


**Webinar 1 – Generating machine-readable workflow diagrams with mochada_kit**

Speaker: Dr Thomas G. Woodcock (IFW Dresden)

Date: 25 November 2025

An introduction to generating standardised, machine-readable materials
modelling and characterisation workflow diagrams (MODA and CHADA)
using the Python package ``mochada_kit``.

`Video recording <https://youtu.be/SsaMwRiFmLg>`__ |
`Event details <https://emmc.eu/events/mammos-werbinar-series-web-1/>`__ |
`mochada_kit <https://github.com/MaMMoS-project/mochada_kit>`__


**Webinar 2 – Making research outputs FAIRer with reproducible software installation (and pixi)**

Speaker: Prof. Hans Fangohr (MPSD)

Date: 16 December 2025

An introduction to reproducible software environments and dependency
management using pixi, supporting the reproducibility and reusability
of scientific results.

`Video recording <https://youtu.be/SnADYRk-ZZ0>`__ |
`Event details <https://emmc.eu/events/mammos-werbinar-series-web-2/>`__ |
`pixi <https://pixi.sh/>`__


**Webinar 3 – Practical use of ontology labels with mammos-entity**

Speaker: Prof. Hans Fangohr (MPSD)

Date: 30 November 2026

A practical demonstration of how ontology labels, physical units
and numerical values can be combined using ``mammos-entity``
to make scientific data machine-readable, interoperable and reusable.

`Video recording <https://youtu.be/h7jla2V8gEM>`__ |
`Event details <https://emmc.eu/events/mammos-webinar-series-web-3/>`__ |
`mammos-entity <https://github.com/MaMMoS-project/mammos-entity>`__ |
`Examples <https://mammos-project.github.io/mammos/examples/mammos-entity/index.html>`__


Lectures and Hands-on Tutorials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Entities in scientific workflows**

Speaker: Prof. Hans Fangohr

European School on Magnetism (ESM), Uppsala, Sweden, August 2026.

An introductory lecture and hands-on tutorial on working with
physical quantities, units, ontology labels and entities in scientific
Python workflows using ``mammos-entity``. The accompanying Jupyter
notebooks demonstrate how to create, process, store and exchange
scientific data enriched with semantic metadata.

`Video recording <https://magnetism.eu/362-recordings.htm>`__ |
`Lecture slides <https://magnetism.eu/esm/2026/slides/esm2026-fangohr-slides.pdf>`__ |
`Tutorial notebooks <https://github.com/fangohr/2026-08-tutorial-entities-european-school-on-magnetism>`__ |
`Run notebooks online <https://mybinder.org/v2/gh/fangohr/2026-08-tutorial-entities-european-school-on-magnetism/HEAD?urlpath=%2Fdoc%2Ftree%2Fnotebooks/index.ipynb>`__
