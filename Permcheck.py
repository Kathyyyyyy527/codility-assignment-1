{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A):\
    n = len(A)\
    seen = set()\
\
    for number in A:\
        # Every number must be between 1 and n.\
        if number < 1 or number > n:\
            return 0\
\
        # Each number can appear only once.\
        if number in seen:\
            return 0\
\
        seen.add(number)\
\
    return 1}