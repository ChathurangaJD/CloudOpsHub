
#!/bin/bash
set -euxo pipefail

dnf install -y docker

systemctl enable --now docker

docker pull "${docker_image}"

docker run -d \
  --name cloudopshub \
  --restart unless-stopped \
  -p 5000:5000 \
  "${docker_image}"
