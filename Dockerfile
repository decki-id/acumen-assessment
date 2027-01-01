# build

FROM python:3.11-slim AS build

WORKDIR /acumen-assessment

RUN apt update && apt install -y gcc libpq-dev

COPY ./requirements.txt /acumen-assessment/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /acumen-assessment/requirements.txt

# run

FROM python:3.11-slim AS prod

WORKDIR /acumen-assessment

ENV TZ=Asia/Jakarta

RUN apt update && apt install -y tzdata gcc libpq-dev && apt autoremove -y

RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime

RUN echo $TZ > /etc/timezone && apt clean && rm -rf /var/lib/apt/lists/*

COPY --from=build /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages

COPY --from=build /usr/local/bin /usr/local/bin

COPY . /acumen-assessment

CMD ["python", "main.py"]
