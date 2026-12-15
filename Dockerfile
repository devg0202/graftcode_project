
FROM python:3.13-bookworm

WORKDIR /usr/app

COPY ./energy_service/ /usr/app/energy_service/

RUN curl -fsSL grft.dev/get/gg | sh && dpkg -i gg.deb && rm gg.deb

EXPOSE 80

CMD ["gg", "--modules", "./energy_service/"]
