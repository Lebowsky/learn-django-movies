from datetime import date

from django.db.models import (
    Model,
    TextField,
    PositiveSmallIntegerField,
    ImageField,
    ManyToManyField,
    DateField, PositiveIntegerField, ForeignKey, SET_NULL, BooleanField, CASCADE,
    SmallIntegerField, EmailField
)
from django.db.models import CharField
from django.forms import SlugField
from django.urls import reverse


class Category(Model):
    name = CharField('Категория', max_length=150)
    description = TextField('Описание')
    url = SlugField(max_length=160)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Actor(Model):
    name = CharField('Имя', max_length=100)
    age = PositiveSmallIntegerField('Возраст', default=0)
    description = TextField('Описание')
    image = ImageField('Изображение', upload_to='actors')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('actor_detail', kwargs={'slug': self.name})

    class Meta:
        verbose_name = 'Актеры и режиссёры'
        verbose_name_plural = 'Актеры и режиссёры'


class Genre(Model):
    """Жанры"""
    name = CharField("Имя", max_length=100)
    description = TextField("Описание")
    url = SlugField(max_length=160)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"


class Movie(Model):
    title = CharField('Название', max_length=100)
    description = TextField('Описание')
    poster = ImageField('Постер', upload_to='movies')
    year = PositiveSmallIntegerField('Дата выхода', default=2019)
    country = CharField('Страна', max_length=30)
    world_premiere = DateField('Примьера в мире', default=date.today)
    budget = PositiveIntegerField('Бюджет', default=0, help_text='Указывать сумму в долларах')
    url = SlugField(max_length=130)
    draft = BooleanField('Черновик', default=False)

    category = ForeignKey(Category, verbose_name='Категория', on_delete=SET_NULL, null=True)

    directors = ManyToManyField(Actor, verbose_name='режиссер', related_name='film_director')
    actors = ManyToManyField(Actor, verbose_name='актеры', related_name='film_actor')
    genres = ManyToManyField(Genre, verbose_name='жанры')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('movie_detail', kwargs={'slug': self.url})

    def get_review(self):
        return self.reviews_set.filter(parent__isnull=True)

    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'


class MoviesShots(Model):
    title = CharField('Заголовок', max_length=100)
    description = TextField('Описание')
    image = ImageField('Изображение', upload_to='movie_shots')
    movie = ForeignKey(Movie, verbose_name='Фильм', on_delete=CASCADE)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Кадр из фильма'
        verbose_name_plural = 'Кадры из фильма'


class RatingStar(Model):
    value = SmallIntegerField('Значение', default=0)

    def __str__(self):
        return f' {self.value}'

    class Meta:
        verbose_name = 'Звезда рейтинга'
        verbose_name_plural = 'Звезды рейтинга'
        ordering = ['-value']


class Rating(Model):
    ip = CharField('IP адрес', max_length=15)
    star = ForeignKey(RatingStar, on_delete=CASCADE, verbose_name='звезда')
    movie = ForeignKey(Movie, on_delete=CASCADE, verbose_name='фильм', related_name='ratings')

    def __str__(self):
        return f' {self.star} - {self.movie}'

    class Meta:
        verbose_name = 'Рейтинг'
        verbose_name_plural = 'Рейтинги'


class Reviews(Model):
    email = EmailField()
    name = CharField('Имя', max_length=100)
    text = TextField('Сообщение', max_length=5000)
    parent = ForeignKey(
        'self', verbose_name='Родитель', on_delete=SET_NULL, blank=True, null=True
    )
    movie = ForeignKey(Movie, verbose_name='фильм', on_delete=CASCADE)

    def __str__(self):
        return f' {self.name} - {self.movie}'

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
