from django import forms
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from .models import Drink, Category


class DrinkFilterForm(forms.Form):
    q = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Поиск...'})
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label='Все категории',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )


class DrinkForm(forms.ModelForm):
    class Meta:
        model = Drink
        fields = ['name', 'category', 'price', 'volume_ml', 'description', 'toppings']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'volume_ml': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'toppings': forms.CheckboxSelectMultiple(attrs={'class': 'list-unstyled'}),
        }

    def clean_price(self):
        if self.cleaned_data['price'] <= 0:
            raise forms.ValidationError('Цена должна быть больше нуля.')
        return self.cleaned_data['price']


class DrinkListView(ListView):
    model = Drink
    template_name = 'menu/drink_list.html'
    context_object_name = 'drinks'
    paginate_by = 9

    def get_queryset(self):
        qs = Drink.objects.all()
        q = self.request.GET.get('q', '')
        cat = self.request.GET.get('category', '')
        d1 = self.request.GET.get('date_from', '')
        d2 = self.request.GET.get('date_to', '')

        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
        if cat.isdigit():
            qs = qs.filter(category_id=int(cat))
        if d1:
            qs = qs.filter(created_at__date__gte=d1)
        if d2:
            qs = qs.filter(created_at__date__lte=d2)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter_form'] = DrinkFilterForm(self.request.GET or None)
        return ctx


class DrinkDetailView(DetailView):
    model = Drink
    template_name = 'menu/drink_detail.html'
    context_object_name = 'drink'


class DrinkCreateView(CreateView):
    model = Drink
    form_class = DrinkForm
    template_name = 'menu/drink_form.html'
    success_url = reverse_lazy('menu:drink_list')

    def form_valid(self, form):
        messages.success(self.request, 'Напиток успешно добавлен!')
        return super().form_valid(form)


class DrinkUpdateView(UpdateView):
    model = Drink
    form_class = DrinkForm
    template_name = 'menu/drink_form.html'

    def get_success_url(self):
        messages.success(self.request, 'Напиток успешно обновлён!')
        return reverse_lazy('menu:drink_detail', kwargs={'pk': self.object.pk})


class DrinkDeleteView(DeleteView):
    model = Drink
    template_name = 'menu/drink_confirm_delete.html'
    success_url = reverse_lazy('menu:drink_list')