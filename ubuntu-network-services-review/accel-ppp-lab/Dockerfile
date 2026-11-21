FROM ubuntu:22.04 AS build
ENV DEBIAN_FRONTEND=noninteractive
RUN printf '#!/bin/sh\nexit 101\n' > /usr/sbin/policy-rc.d && chmod +x /usr/sbin/policy-rc.d
RUN apt-get update && apt-get install -y --no-install-recommends build-essential cmake libssl-dev libpcre2-dev
COPY accel-ppp-1.14.0.tar.gz /tmp/source.tar.gz
RUN mkdir /src && tar -xzf /tmp/source.tar.gz --strip-components=1 -C /src && \
    cmake -S /src -B /build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DLIB_SUFFIX= \
      -DBUILD_IPOE_DRIVER=FALSE -DBUILD_VLAN_MON_DRIVER=FALSE -DBUILD_PPTP_DRIVER=FALSE && \
    cmake --build /build -j1 && DESTDIR=/out cmake --install /build

FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN printf '#!/bin/sh\nexit 101\n' > /usr/sbin/policy-rc.d && chmod +x /usr/sbin/policy-rc.d
RUN apt-get update && apt-get install -y --no-install-recommends \
    libssl3 libpcre2-8-0 bind9 bind9-utils dnsutils dnsmasq-base iproute2 iputils-ping \
    ppp pppoe python3 tini && rm -rf /var/lib/apt/lists/*
COPY --from=build /out/ /
COPY accel-ppp.conf named.conf db.lab dnsmasq.conf /etc/lab/
COPY entrypoint.sh healthcheck.sh /usr/local/sbin/
RUN chmod +x /usr/local/sbin/entrypoint.sh /usr/local/sbin/healthcheck.sh
HEALTHCHECK --interval=30s --timeout=8s --start-period=20s --retries=3 CMD ["/usr/local/sbin/healthcheck.sh"]
ENTRYPOINT ["/usr/bin/tini", "--", "/usr/local/sbin/entrypoint.sh"]
