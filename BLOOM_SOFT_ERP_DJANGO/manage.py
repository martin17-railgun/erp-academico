#!/usr/bin/env python
"""Punto de entrada de Django para BLOOM SOFT ECUADOR."""
import os
import sys

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bloom_soft.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
