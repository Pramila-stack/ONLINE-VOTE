from django import forms


class VoteForm(forms.Form):
    option = forms.ModelChoiceField(queryset=None,widget=forms.RadioSelect)

    def __init__(self,*args,poll=None,**kwargs):
        super().__init__(*args,**kwargs)