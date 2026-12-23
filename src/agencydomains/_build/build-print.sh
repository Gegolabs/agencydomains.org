#!/bin/bash
# Interior de imprenta 6×9 de este libro (edición ES). Ver src/_imprenta/build-print.sh.
exec bash "$( cd "$( dirname "${BASH_SOURCE[0]}" )/../../_imprenta" && pwd )/build-print.sh" agencydomains
