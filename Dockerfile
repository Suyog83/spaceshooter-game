# Use Ubuntu as base image
FROM ubuntu:20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV ANDROID_HOME=/opt/android-sdk
ENV ANDROID_SDK_ROOT=${ANDROID_HOME}
ENV ANDROID_NDK_HOME=/opt/android-ndk
ENV PATH=${PATH}:${ANDROID_HOME}/cmdline-tools/latest/bin:${ANDROID_HOME}/platform-tools:${ANDROID_NDK_HOME}

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    git \
    python3 \
    python3-pip \
    python3-dev \
    openjdk-11-jdk \
    wget \
    unzip \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip3 install --upgrade pip
RUN pip3 install buildozer cython==0.29.19

# Install Android SDK
RUN mkdir -p ${ANDROID_HOME}/cmdline-tools && \
    wget -q --retry-connrefused --waitretry=1 --read-timeout=20 --timeout=15 -t 3 https://dl.google.com/android/repository/commandlinetools-linux-6858069_latest.zip -O /tmp/android-sdk.zip && \
    unzip -q /tmp/android-sdk.zip -d /tmp && \
    mv /tmp/cmdline-tools ${ANDROID_HOME}/cmdline-tools/latest && \
    rm /tmp/android-sdk.zip

# Accept Android SDK licenses
RUN yes | ${ANDROID_HOME}/cmdline-tools/latest/bin/sdkmanager --sdk_root=${ANDROID_HOME} --licenses

# Install Android SDK components
RUN ${ANDROID_HOME}/cmdline-tools/latest/bin/sdkmanager --sdk_root=${ANDROID_HOME} "platform-tools" "platforms;android-30" "build-tools;30.0.3"

# Install Android NDK
RUN mkdir -p ${ANDROID_NDK_HOME} && \
    wget -q --retry-connrefused --waitretry=1 --read-timeout=20 --timeout=15 -t 3 https://dl.google.com/android/repository/android-ndk-r21d-linux-x86_64.zip -O /tmp/android-ndk.zip && \
    unzip -q /tmp/android-ndk.zip -d /opt && \
    mv /opt/android-ndk-r21d ${ANDROID_NDK_HOME} && \
    rm /tmp/android-ndk.zip

# Set working directory
WORKDIR /app

# Copy project files
COPY . /app/

# Create a non-root user
RUN useradd -m builder && \
    chown -R builder:builder /app

# Switch to non-root user
USER builder

# Build the APK
CMD ["buildozer", "android", "debug"] 