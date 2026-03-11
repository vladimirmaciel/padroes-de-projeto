from abc import ABC, abstractmethod


# 1. A Interface (ou Classe Abstrata) para os Observadores (Assinantes)
class Observer(ABC):
    @abstractmethod
    def update(self, origin: str, message: str) -> None:
        """Recebe a atualização do Subject (Publicador)."""
        pass


# 2. A Interface para o Subject (Publicador / Canal)
class Subject(ABC):
    @abstractmethod
    def attach(self, observer: Observer) -> None:
        """Adiciona um observador à lista."""
        pass

    @abstractmethod
    def detach(self, observer: Observer) -> None:
        """Remove um observador da lista."""
        pass

    @abstractmethod
    def notify(self, message: str) -> None:
        """Notifica todos os observadores inscritos."""
        pass


# 3. O Publicador Concreto (Ex: Um Canal do YouTube ou Blog)
class CanalDeNoticias(Subject):
    def __init__(self, nome: str):
        self.nome = nome
        self._observers: list[Observer] = []
        self._ultimas_noticias: list[str] = []

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)
            print(f"[{self.nome}] Novo assinante registrado.")

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)
            print(f"[{self.nome}] Assinante removido.")

    def notify(self, message: str) -> None:
        print(f"\n--- [{self.nome}] Notificando {len(self._observers)} assinantes... ---")
        for observer in self._observers:
            observer.update(origin=self.nome, message=message)

    def publicar_nova_noticia(self, noticia: str) -> None:
        """Método de negócio que altera o estado e dispara as notificações."""
        print(f"\n[{self.nome}] Nova notícia publicada: '{noticia}'")
        self._ultimas_noticias.append(noticia)
        # Ao mudar o estado (nova notícia), avisamos todo mundo
        self.notify(message=noticia)


# 4. Os Observadores Concretos (Ex: Pessoas com diferentes meios de contato)
class EmailSubscriber(Observer):
    def __init__(self, email: str):
        self.email = email

    def update(self, origin: str, message: str) -> None:
        print(f"  📧 Email para {self.email}: Novo conteúdo em {origin} -> {message}")


class SMSSubscriber(Observer):
    def __init__(self, phone: str):
        self.phone = phone

    def update(self, origin: str, message: str) -> None:
        print(f"  📱 SMS para {self.phone}: {origin} postou -> {message}")


class PushNotificationSubscriber(Observer):
    def __init__(self, device_id: str):
        self.device_id = device_id

    def update(self, origin: str, message: str) -> None:
        print(f"  🔔 Push no device [{self.device_id}]: Notificação de {origin} -> {message}")


# --- Simulando o uso no mundo real ---
if __name__ == "__main__":
    # Criamos o nosso subject (Canal/Publicador)
    canal_tecnologia = CanalDeNoticias(nome="DevTech News")

    # Criamos nossos inscritos (Observadores)
    user_alice = EmailSubscriber("alice@example.com")
    user_bob = SMSSubscriber("+5511999999999")
    user_charlie = PushNotificationSubscriber("iPhone-15-Charlie")

    # Eles se inscrevem no canal
    print("\n--- INSCRIÇÕES ---")
    canal_tecnologia.attach(user_alice)
    canal_tecnologia.attach(user_bob)
    canal_tecnologia.attach(user_charlie)

    # O canal publica algo novo (Neste momento, todos são notificados sozinhos)
    canal_tecnologia.publicar_nova_noticia("Lançamento do Python 3.13 com JIT habilitado!")

    # Alguém resolve cancelar a inscrição
    print("\n--- CANCELAMENTO ---")
    canal_tecnologia.detach(user_bob)

    # Nova publicação apenas para os restantes
    canal_tecnologia.publicar_nova_noticia("Django 6.0 será focado 100% em assincronismo (rumor)")
