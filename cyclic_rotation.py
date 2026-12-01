{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A, K):\
    if not A:\
        return A\
\
    n = len(A)\
    steps = K % n\
    result = [0] * n\
\
    # Move each number to its new position, wrapping around at the end.\
    for i in range(n):\
        new_position = (i + steps) % n\
        result[new_position] = A[i]\
\
    return result}