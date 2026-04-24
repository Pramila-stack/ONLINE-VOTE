from django import forms

from vote.models import Option, Poll


class VoteForm(forms.Form):
    option = forms.ModelChoiceField(queryset=None,widget=forms.RadioSelect)

    def __init__(self,poll,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['option'].queryset = poll.options.all()

class PollForm(forms.ModelForm):
    class Meta:
        model = Poll
        fields = ["question","end_at"]

        widgets = {
            'question':forms.TextInput(attrs={"class": "form-control" ,"placeholder":"Enter the question?" }),
            'end_at': forms.TextInput(attrs={'class':'form-control','type':'datetime-local'})
            }
        

class OptionForm(forms.Form):
    option1 = forms.CharField(label= "Option 1")
    option2 = forms.CharField(label= "Option 2")
    option3 = forms.CharField(label= "Option 3")
    option4 = forms.CharField(label= "Option 4")
