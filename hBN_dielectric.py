# 
import numpy as np
import matplotlib.pyplot as plt

#Oscillator parameters
params = {
    'perp' : dict(eps_inf = 4.87, wTO = 1370.0, wLO = 1610.0, gamma=5.1),
    'pll' : dict(eps_inf = 2.95, wTO = 780.0, wLO = 830.0, gamma=4.5)
}


def lorentz_eps(w, eps_inf, wTO, wLO, gamma):
    return eps_inf * (1 + (wLO**2 - wTO**2) / (wTO**2 - w**2 - 1j*gamma*w))

w = np.linspace(700, 1700, 4000)
eps_perp = lorentz_eps(w, **params['perp'])
eps_pll = lorentz_eps(w, **params['pll'])

plt.plot(w,eps_perp.real, label = r'Re_Inplane')
plt.plot(w,eps_pll.real, label = r'Re_Out-of-plane')

plt.plot(w, eps_perp.imag, label = r'Imaginary_Inplane')
plt.plot(w, eps_pll.imag, label = r'Imaginary_Out-of-plane')

plt.axhline(0, color='gray', lw=0.8)
plt.ylim(-30, 30)
plt.xlabel('Wavenumber (cm-1})') 
plt.ylabel(r'Re and Im_ε')
plt.legend()
plt.grid(alpha=0.3)
plt.show()

eps_perp = lorentz_eps(w, eps_inf=4.87, wTO=1370.0, wLO=1610.0, gamma=5.0)
eps_pll  = lorentz_eps(w, eps_inf=2.95, wTO=780.0,  wLO=830.0,  gamma=4.0)

# verify gamma
def fwhm(w, im_eps):
    peak = im_eps.max()
    above_half = w[im_eps >= peak/2]
    return above_half.max() - above_half.min()

print('FWHM in-plane:', fwhm(w, eps_perp.imag))
print('FWHM out-of-plane:', fwhm(w, eps_pll.imag))