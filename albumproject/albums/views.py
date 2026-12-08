
from django.shortcuts import render, redirect, get_object_or_404
from .models import Album


# HOME PAGE
def home(request):
    return render(request, 'albums/home.html')


# CREATE - ADD ALBUM
def add_album(request):

    if request.method == 'POST':

        album_name = request.POST.get('album_name', '').strip()
        artist = request.POST.get('artist', '').strip()
        genre = request.POST.get('genre', '').strip()
        year = request.POST.get('year', '').strip()

        if album_name and artist and genre and year:

            Album.objects.create(
                album_name=album_name,
                artist=artist,
                genre=genre,
                year=year
            )

            return redirect('album_list')

    return render(request, 'albums/add_album.html')


# READ - VIEW ALL ALBUMS
def album_list(request):

    albums = Album.objects.all()

    return render(
        request,
        'albums/album_list.html',
        {'albums': albums}
    )


# UPDATE - EDIT ALBUM
def edit_album(request, id):

    album = get_object_or_404(Album, id=id)

    if request.method == 'POST':

        album.album_name = request.POST.get('album_name', '').strip()
        album.artist = request.POST.get('artist', '').strip()
        album.genre = request.POST.get('genre', '').strip()
        album.year = request.POST.get('year', '').strip()

        if (album.album_name and album.artist
            and album.genre and album.year):

            album.save()

            return redirect('album_list')

    return render(
        request,
        'albums/edit_album.html',
        {'album': album}
    )


# DELETE - REMOVE ALBUM
def delete_album(request, id):

    album = get_object_or_404(Album, id=id)

    if request.method == 'POST':
        album.delete()

    return redirect('album_list')
def delete_album(request, id):

    album = get_object_or_404(Album, id=id)

    if request.method == 'POST':
        album.delete()

    return redirect('album_list')