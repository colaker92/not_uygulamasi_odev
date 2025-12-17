import time
from datetime import datetime
from plyer import notification

if __name__ == "__main__":
    # Kullanıcıdan Başlık,Mesaj ve Saat bilgisi aldık
    baslik = input("Bir Görev Giriniz: ")
    mesaj = input("Mesajınızı Giriniz: ")
    zaman_str = input("Ne zaman gösterilsin? (HH:MM formatında): ")

    # Girilen zamanı parçala
    hedef_saat, hedef_dakika = map(int, zaman_str.split(":"))

    print(f"{gorev} görevi {hedef_saat:02d}:{hedef_dakika:02d}'da gösterilecek...")

    # Sürekli zamanı kontrol et
    while True:
        simdi = datetime.now()
        if simdi.hour == hedef_saat and simdi.minute == hedef_dakika:
            notification.notify(
                title=baslik,
                message=mesaj,
                timeout=10
            )
            break  # Bildirim çıktıktan sonra döngüyü bitir
        time.sleep(20)  # 20 saniyede bir kontrol et