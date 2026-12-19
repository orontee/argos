=======================
 Contributing to Argos
=======================

Policy on AI generated contributions
------------------------------------

Argos is a hobby project, started for technical interest and
eventually became daily used… at least by its author and its
children. Human contributions are highly welcome.

On the other hand, I do not accept contributions (code, documentation,
tests, translations) that were generated in whole or in part by AI
tools or LLMs. This is for two reasons:

- I am not willing to review machine-generated code; It's currently
  part of my professional daily life and it's enough for me.

- The copyright status of AI-generated output is unclear, and I want
  to keep the licensing of this project unambiguous.

Using AI tools for spell checking, translating your own text or to
help understand and debug the code is fine. If in doubt, ask
first. When opening a pull request you certify you wrote it; If it
appears to be AI-generated, it may be closed without review.

This policy is not a permanent position: I may revisit it if the legal
situation becomes clearer or professional life changes. For now,
please, fork if you don't agree with this policy and vibe your own
path.

Build and run from sources
--------------------------


One can install dependencies and configure pre-commit hooks in a
dedicated virtual Python environment using ``poetry``:

.. code-block:: bash

   $ poetry env activate
   $ poetry install --with=dev
   $ poetry run pre-commit install

Pre-commit hooks run ``mypy`` check and make sure code is properly
formatted (using ``black`` and ``isort``).

The `Meson Build System <https://mesonbuild.com>`_ is configured to
build, install, manage translations, and run tests.

Setup the ``builddir`` build directory:

.. code-block:: bash

   $ poetry run meson setup --wipe --prefix="${PWD}/install" builddir

Then run the application with:

.. code-block:: bash

   $ poetry run meson compile -C builddir
   $ poetry run meson install -C builddir
   $ PYTHONPATH="${PWD}/install/share/argos:${PYTHONPATH}" \
        poetry run install/bin/argos


Using Flatpak
~~~~~~~~~~~~~

Build and install for current user with:

.. code-block:: bash

   $ flatpak-builder --user --install \
                     --force-clean \
                     builddir io.github.orontee.Argos.json

You may have to install the expected sdk and runtime, but Flatpak will
warn you about that.

Then to start the application use your desktop environment launcher,
or from a shell run:

.. code-block:: bash

   $ flatpak run io.github.orontee.Argos

Note that the Python interpreter of the Flatpak environment is CPython
3.10.

To debug when using Flatpak, one can run a shell in sandbox and call
the application through ``pdb``:

.. code-block:: bash

   $ flatpak run --devel --command=sh io.github.orontee.Argos
   [📦 io.github.orontee.Argos ~]$ G_MESSAGES_DEBUG=all \
                                   python3 -m pdb /app/bin/argos \
                                           --debug

It's also worth reading `GTK documentation on interactive debugging
<https://docs.gtk.org/gtk3/running.html#interactive-debugging>`_.

Dependencies
------------


Python runtime dependencies can be added using ``poetry add``. Once
the code is ready, one must update the file used for Flatpak
packaging.

Flatpak builder install runtime dependencies described in the file
`pypi-dependencies.yaml </pypi-dependencies.yaml>`_.

It can be updated from `pyproject.toml </pyproject.toml>`_ file in two
steps using `flatpak-builder-tools
<https://github.com/flatpak/flatpak-builder-tools>`_:

.. code-block:: bash

   $ poetry export --format=requirements.txt \
                   --without-hashes \
                   --only=main > requirements.txt
   $ gawk -i inplace '!/^(pygobject|pycairo)/' requirements.txt
   $ flatpak-pip-generator --runtime=org.gnome.Sdk//51 \
                           --requirements-file=requirements.txt \
                           --yaml --output=pypi-dependencies

Note that one may have to reorder dependencies and switch to
different sources depending on what is available in the runtime to
build packages.

Build dependencies are listed in the `Containerfile </Containerfile>`_.

Dependencies may be locked from Poetry point of view. In order to list
possible dependencies updates run ``poetry show --latest
--top-level``.

Tests
-----

Run checks for metadata validity and unit tests through:

.. code-block:: bash

   $ poetry run meson setup --wipe builddir
   $ poetry run meson test --verbose -C builddir

Set ``ARGOS_SLOW_TESTS=1`` to run tests that wait on real delays.

Unit tests are implemented using the ``unittest`` framework from the
standard library.

For coverage reporting:

.. code-block:: bash

   $ poetry run coverage run -m unittest discover tests/
   $ poetry run coverage report

To run tests with a specific version of Python, say 3.11:

.. code-block:: bash

   $ buildah bud -t argos-dev --target dev .
   $ podman run --rm --env PYTHON_VERSION=3.11 \
                -v "${PWD}:/opt/argos" argos-dev \
                bash -c '
                    pushd /opt/argos/ &&
                    eval "$(pyenv init -)" &&
                    pyenv install -v "${PYTHON_VERSION}" &&
                    export PYENV_VERSION="${PYTHON_VERSION}" &&
                    poetry env use "${PYENV_VERSION}" &&
                    poetry install --no-interaction --with=dev &&
                    poetry run meson setup builddir --wipe &&
                    poetry run meson test --verbose -C builddir'


Checks for metadata validity are also provided through:

.. code-block:: bash

   $ poetry run meson setup builddir
   $ poetry run meson test --verbose -C builddir

Release
-------

First, prepare the release with:

.. code-block:: bash

   $ poetry run ./scripts/release-version

Review, complete or update the suggested changes carefully; Make sure
translations and screenshots are up-to-date. Commit, tag, push and
create a pre-release with:

.. code-block:: bash

   $ VERSION=$(poetry version --short)
   $ git commit -a -m "Update to version ${VERSION}"
   $ git tag --sign "v${VERSION}"
   $ git push origin; git push --tags origin
   $ rm -rf builddir
   $ meson setup builddir
   $ meson compile -C builddir create-github-pre-release


Make a pull request to the technical repository
`flathub/io.github.orontee.Argos
<https://github.com/flathub/io.github.orontee.Argos>`_ to publish the
release through Flathub.

Update the Git repository underlying the dedicated `AUR package
<https://aur.archlinux.org/packages/argos>`_.

Finally, run the following command to commit version bump for next
release:

.. code-block:: bash

   $ poetry run ./scripts/prepare-next-release

Architecture
------------

Part of the architecture is documented using `Structurizr DSL
<https://github.com/structurizr/dsl/>`_ and adopt `C4 model
<https://c4model.com/>`_ for visualizing software architecture.

More details here: `Architecture </docs/architecture.rst>`_.

Updating architecture diagrams
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


To validate, export, etc. files using `Structurizr DSL
<https://github.com/structurizr/dsl/>`_, one must uses the
`Structurizr CLI <https://github.com/structurizr/cli/>`_. For example,
to export to SVG format (with Graphviz installed):

.. code-block:: bash

   $ pushd docs
   $ podman pull --quiet structurizr/cli:latest
   $ podman run -it --rm -v $PWD:/usr/local/structurizr \
                structurizr/cli \
                export -workspace workspace.dsl -format dot
   $ for dotfile in *.dot; do \
       dot -Tsvg "${dotfile}" -o \
           $(basename "${dotfile}" .dot \
           | cut -d'-' -f2-).svg; \
     done

Screenshots
-----------

Since Argos is distributed through Debian, its content must respect
the `Debian Social Contract
<https://www.debian.org/social_contract>`_, screenshots included: Make
sure that the album art visible in screenshots is under `CC BY-SA
<https://creativecommons.org/licenses/by-sa/4.0/>`_.

To this end, a fake music library is provided under
``/tests/data/fake-music-library``; All image files in that library are
under `CC BY-SA
<https://creativecommons.org/licenses/by-sa/4.0/>`_.

Since Argos is distributed through Flathub some restrictions apply to
screenshots (size, ratio, padding, etc.). The build will check those
restrictions for the URLs in the screenshots section of the `AppStream
metadata file <../data/io.github.orontee.Argos.appdata.xml.in>`_.

Thus one must push new image to a dedicated branch, update the URLs,
and build for new images to be checked.

To remove horizontal padding and resize to 900px width with
`ImageMagick <https://imagemagick.org/index.php>`_ installed:

.. code-block:: bash

   $ mkdir docs/cleaned_image
   $ pushd docs/cleaned_image
   $ for imgfile in ../*.png; do
           convert "${imgfile}" -trim +repage -resize 900 \
                   > $(basename "${imgfile}");
     done
