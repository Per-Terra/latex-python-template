FROM paperist/texlive-ja:latest

ENV DEBIAN_FRONTEND=noninteractive

# Install common packages
# ca-certificates  : for HTTPS support in curl
# curl             : for installing Node.js and uv
# git              : for version control
# locales          : for setting locale to en_US.UTF-8
# make             : for installing App::cpanminus Perl package
# openssh-client   : for SSH support in git
# python3          : for running Python scripts
# python3-pygments : for syntax highlighting in LaTeX documents using the minted package
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        git \
        locales \
        make \
        openssh-client \
        python3 \
        python3-pygments && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Add en_US.UTF-8 locale
# This is necessary when using the pgf backend in matplotlib
RUN sed -i 's/# en_US.UTF-8 UTF-8/en_US.UTF-8 UTF-8/' /etc/locale.gen && dpkg-reconfigure locales

# Install Node.js LTS and enable Corepack (for Yarn, npm, pnpm)
RUN curl -fsSL https://deb.nodesource.com/setup_lts.x -o /tmp/nodesource_setup.sh && \
    bash /tmp/nodesource_setup.sh && \
    apt-get update && \
    apt-get install -y --no-install-recommends nodejs && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* /tmp/nodesource_setup.sh && \
    corepack enable

# Install Perl packages (latexindent dependencies)
RUN cpan -T -i App::cpanminus && \
    cpanm --notest YAML::Tiny File::HomeDir

# LaTeX packages
# chktex      : LaTeX semantic checker
# latexindent : LaTeX code formatter
# pgf         : PGF and TikZ graphics package
RUN tlmgr update --self && \
    tlmgr install \
        chktex \
        latexindent \
        pgf

# Install uv (Python package and project manager)
RUN curl -fsSL https://astral.sh/uv/install.sh | sh
