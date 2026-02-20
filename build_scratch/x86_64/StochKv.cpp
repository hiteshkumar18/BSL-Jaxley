/* Created by Language version: 7.7.0 */
/* NOT VECTORIZED */
#define NRN_VECTORIZED 0
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "mech_api.h"
#undef PI
#define nil 0
#define _pval pval
// clang-format off
#include "md1redef.h"
#include "section_fwd.hpp"
#include "nrniv_mf.h"
#include "md2redef.h"
#include "nrnconf.h"
// clang-format on
#include "neuron/cache/mechanism_range.hpp"
#include <vector>
using std::size_t;
static auto& std_cerr_stream = std::cerr;
static constexpr auto number_of_datum_variables = 5;
static constexpr auto number_of_floating_point_variables = 21;
namespace {
template <typename T>
using _nrn_mechanism_std_vector = std::vector<T>;
using _nrn_model_sorted_token = neuron::model_sorted_token;
using _nrn_mechanism_cache_range = neuron::cache::MechanismRange<number_of_floating_point_variables, number_of_datum_variables>;
using _nrn_mechanism_cache_instance = neuron::cache::MechanismInstance<number_of_floating_point_variables, number_of_datum_variables>;
using _nrn_non_owning_id_without_container = neuron::container::non_owning_identifier_without_container;
template <typename T>
using _nrn_mechanism_field = neuron::mechanism::field<T>;
template <typename... Args>
void _nrn_mechanism_register_data_fields(Args&&... args) {
  neuron::mechanism::register_data_fields(std::forward<Args>(args)...);
}
}
 
#if !NRNGPU
#undef exp
#define exp hoc_Exp
#if NRN_ENABLE_ARCH_INDEP_EXP_POW
#undef pow
#define pow hoc_pow
#endif
#endif
 
#define nrn_init _nrn_init__StochKv
#define _nrn_initial _nrn_initial__StochKv
#define nrn_cur _nrn_cur__StochKv
#define _nrn_current _nrn_current__StochKv
#define nrn_jacob _nrn_jacob__StochKv
#define nrn_state _nrn_state__StochKv
#define _net_receive _net_receive__StochKv 
#define ChkProb ChkProb__StochKv 
#define _f_trates _f_trates__StochKv 
#define setRNG setRNG__StochKv 
#define states states__StochKv 
#define trates trates__StochKv 
 
#define _threadargscomma_ /**/
#define _threadargsprotocomma_ /**/
#define _internalthreadargsprotocomma_ /**/
#define _threadargs_ /**/
#define _threadargsproto_ /**/
#define _internalthreadargsproto_ /**/
 	/*SUPPRESS 761*/
	/*SUPPRESS 762*/
	/*SUPPRESS 763*/
	/*SUPPRESS 765*/
	 extern double *hoc_getarg(int);
 
#define t nrn_threads->_t
#define dt nrn_threads->_dt
#define gamma _ml->template fpfield<0>(_iml)
#define gamma_columnindex 0
#define eta _ml->template fpfield<1>(_iml)
#define eta_columnindex 1
#define gkbar _ml->template fpfield<2>(_iml)
#define gkbar_columnindex 2
#define deterministic _ml->template fpfield<3>(_iml)
#define deterministic_columnindex 3
#define ik _ml->template fpfield<4>(_iml)
#define ik_columnindex 4
#define gk _ml->template fpfield<5>(_iml)
#define gk_columnindex 5
#define N _ml->template fpfield<6>(_iml)
#define N_columnindex 6
#define n _ml->template fpfield<7>(_iml)
#define n_columnindex 7
#define N0 _ml->template fpfield<8>(_iml)
#define N0_columnindex 8
#define N1 _ml->template fpfield<9>(_iml)
#define N1_columnindex 9
#define n0_n1 _ml->template fpfield<10>(_iml)
#define n0_n1_columnindex 10
#define n1_n0 _ml->template fpfield<11>(_iml)
#define n1_n0_columnindex 11
#define ek _ml->template fpfield<12>(_iml)
#define ek_columnindex 12
#define scale_dens _ml->template fpfield<13>(_iml)
#define scale_dens_columnindex 13
#define n0_n1_new _ml->template fpfield<14>(_iml)
#define n0_n1_new_columnindex 14
#define Dn _ml->template fpfield<15>(_iml)
#define Dn_columnindex 15
#define DN0 _ml->template fpfield<16>(_iml)
#define DN0_columnindex 16
#define DN1 _ml->template fpfield<17>(_iml)
#define DN1_columnindex 17
#define Dn0_n1 _ml->template fpfield<18>(_iml)
#define Dn0_n1_columnindex 18
#define Dn1_n0 _ml->template fpfield<19>(_iml)
#define Dn1_n0_columnindex 19
#define _g _ml->template fpfield<20>(_iml)
#define _g_columnindex 20
#define _ion_ek *(_ml->dptr_field<0>(_iml))
#define _p_ion_ek static_cast<neuron::container::data_handle<double>>(_ppvar[0])
#define _ion_ik *(_ml->dptr_field<1>(_iml))
#define _p_ion_ik static_cast<neuron::container::data_handle<double>>(_ppvar[1])
#define _ion_dikdv *(_ml->dptr_field<2>(_iml))
#define rng	*_ppvar[3].get<double*>()
#define _p_rng _ppvar[3].literal_value<void*>()
#define area	(*(_ml->dptr_field<4>(_iml)))
 static _nrn_mechanism_cache_instance _ml_real{nullptr};
static _nrn_mechanism_cache_range *_ml{&_ml_real};
static size_t _iml{0};
static Datum *_ppvar;
 static int hoc_nrnpointerindex =  3;
 static Prop* _extcall_prop;
 /* _prop_id kind of shadows _extcall_prop to allow validity checking. */
 static _nrn_non_owning_id_without_container _prop_id{};
 /* external NEURON variables */
 extern double celsius;
 /* declaration of user functions */
 static void _hoc_BnlDev(void);
 static void _hoc_ChkProb(void);
 static void _hoc_SigmoidRate(void);
 static void _hoc_brand(void);
 static void _hoc_setRNG(void);
 static void _hoc_strap(void);
 static void _hoc_states(void);
 static void _hoc_trates(void);
 static void _hoc_urand(void);
 static int _mechtype;
extern void _nrn_cacheloop_reg(int, int);
extern void hoc_register_limits(int, HocParmLimits*);
extern void hoc_register_units(int, HocParmUnits*);
extern void nrn_promote(Prop*, int, int);
 
#define NMODL_TEXT 1
#if NMODL_TEXT
static void register_nmodl_text_and_filename(int mechtype);
#endif
 static void _hoc_setdata();
 /* connect user functions to hoc names */
 static VoidFunc hoc_intfunc[] = {
 {"setdata_StochKv", _hoc_setdata},
 {"BnlDev_StochKv", _hoc_BnlDev},
 {"ChkProb_StochKv", _hoc_ChkProb},
 {"SigmoidRate_StochKv", _hoc_SigmoidRate},
 {"brand_StochKv", _hoc_brand},
 {"setRNG_StochKv", _hoc_setRNG},
 {"strap_StochKv", _hoc_strap},
 {"states_StochKv", _hoc_states},
 {"trates_StochKv", _hoc_trates},
 {"urand_StochKv", _hoc_urand},
 {0, 0}
};
 
/* Direct Python call wrappers to density mechanism functions.*/
 static double _npy_BnlDev(Prop*);
 static double _npy_ChkProb(Prop*);
 static double _npy_SigmoidRate(Prop*);
 static double _npy_brand(Prop*);
 static double _npy_setRNG(Prop*);
 static double _npy_strap(Prop*);
 static double _npy_states(Prop*);
 static double _npy_trates(Prop*);
 static double _npy_urand(Prop*);
 
static NPyDirectMechFunc npy_direct_func_proc[] = {
 {"BnlDev", _npy_BnlDev},
 {"ChkProb", _npy_ChkProb},
 {"SigmoidRate", _npy_SigmoidRate},
 {"brand", _npy_brand},
 {"setRNG", _npy_setRNG},
 {"strap", _npy_strap},
 {"states", _npy_states},
 {"trates", _npy_trates},
 {"urand", _npy_urand},
 {0, 0}
};
#define BnlDev BnlDev_StochKv
#define SigmoidRate SigmoidRate_StochKv
#define brand brand_StochKv
#define strap strap_StochKv
#define urand urand_StochKv
 extern double BnlDev( double , double );
 extern double SigmoidRate( double , double , double , double );
 extern double brand( double , double );
 extern double strap( double );
 extern double urand( );
 /* declare global and static user variables */
 #define gind 0
 #define _gth 0
#define P_b P_b_StochKv
 double P_b = 0;
#define P_a P_a_StochKv
 double P_a = 0;
#define Rb Rb_StochKv
 double Rb = 0.002;
#define Ra Ra_StochKv
 double Ra = 0.02;
#define a a_StochKv
 double a = 0;
#define b b_StochKv
 double b = 0;
#define ntau ntau_StochKv
 double ntau = 0;
#define ninf ninf_StochKv
 double ninf = 0;
#define qa qa_StochKv
 double qa = 9;
#define q10 q10_StochKv
 double q10 = 2.3;
#define tha tha_StochKv
 double tha = -40;
#define tadj tadj_StochKv
 double tadj = 0;
#define temp temp_StochKv
 double temp = 23;
#define usetable usetable_StochKv
 double usetable = 1;
#define vmax vmax_StochKv
 double vmax = 100;
#define vmin vmin_StochKv
 double vmin = -120;
 /* some parameters have upper and lower limits */
 static HocParmLimits _hoc_parm_limits[] = {
 {"usetable_StochKv", 0, 1},
 {0, 0, 0}
};
 static HocParmUnits _hoc_parm_units[] = {
 {"tha_StochKv", "mV"},
 {"Ra_StochKv", "/ms"},
 {"Rb_StochKv", "/ms"},
 {"temp_StochKv", "degC"},
 {"vmin_StochKv", "mV"},
 {"vmax_StochKv", "mV"},
 {"a_StochKv", "/ms"},
 {"b_StochKv", "/ms"},
 {"ntau_StochKv", "ms"},
 {"gamma_StochKv", "pS"},
 {"eta_StochKv", "1/um2"},
 {"gkbar_StochKv", "S/cm2"},
 {"ik_StochKv", "mA/cm2"},
 {"gk_StochKv", "S/cm2"},
 {0, 0}
};
 static double N10 = 0;
 static double N00 = 0;
 static double delta_t = 0.01;
 static double n1_n00 = 0;
 static double n0_n10 = 0;
 static double n0 = 0;
 static double v = 0;
 /* connect global user variables to hoc */
 static DoubScal hoc_scdoub[] = {
 {"tha_StochKv", &tha_StochKv},
 {"qa_StochKv", &qa_StochKv},
 {"Ra_StochKv", &Ra_StochKv},
 {"Rb_StochKv", &Rb_StochKv},
 {"temp_StochKv", &temp_StochKv},
 {"q10_StochKv", &q10_StochKv},
 {"vmin_StochKv", &vmin_StochKv},
 {"vmax_StochKv", &vmax_StochKv},
 {"a_StochKv", &a_StochKv},
 {"b_StochKv", &b_StochKv},
 {"ninf_StochKv", &ninf_StochKv},
 {"ntau_StochKv", &ntau_StochKv},
 {"tadj_StochKv", &tadj_StochKv},
 {"P_a_StochKv", &P_a_StochKv},
 {"P_b_StochKv", &P_b_StochKv},
 {"usetable_StochKv", &usetable_StochKv},
 {0, 0}
};
 static DoubVec hoc_vdoub[] = {
 {0, 0, 0}
};
 static double _sav_indep;
 extern void _nrn_setdata_reg(int, void(*)(Prop*));
 static void _setdata(Prop* _prop) {
 _extcall_prop = _prop;
 _prop_id = _nrn_get_prop_id(_prop);
 neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
_ppvar = _nrn_mechanism_access_dparam(_prop);
 Node * _node = _nrn_mechanism_access_node(_prop);
v = _nrn_mechanism_access_voltage(_node);
 }
 static void _hoc_setdata() {
 Prop *_prop, *hoc_getdata_range(int);
 _prop = hoc_getdata_range(_mechtype);
   _setdata(_prop);
 hoc_retpushx(1.);
}
 static void nrn_alloc(Prop*);
static void nrn_init(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
static void nrn_state(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
 static void nrn_cur(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
static void nrn_jacob(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
 
static int _ode_count(int);
 /* connect range variables in _p that hoc is supposed to know about */
 static const char *_mechanism[] = {
 "7.7.0",
"StochKv",
 "gamma_StochKv",
 "eta_StochKv",
 "gkbar_StochKv",
 "deterministic_StochKv",
 0,
 "ik_StochKv",
 "gk_StochKv",
 "N_StochKv",
 0,
 "n_StochKv",
 "N0_StochKv",
 "N1_StochKv",
 "n0_n1_StochKv",
 "n1_n0_StochKv",
 0,
 "rng_StochKv",
 0};
 extern Node* nrn_alloc_node_;
 static Symbol* _k_sym;
 
 /* Used by NrnProperty */
 static _nrn_mechanism_std_vector<double> _parm_default{
     30, /* gamma */
     0, /* eta */
     0.75, /* gkbar */
     0, /* deterministic */
 }; 
 
 
extern Prop* need_memb(Symbol*);
static void nrn_alloc(Prop* _prop) {
  Prop *prop_ion{};
  Datum *_ppvar{};
   _ppvar = nrn_prop_datum_alloc(_mechtype, 5, _prop);
    _nrn_mechanism_access_dparam(_prop) = _ppvar;
     _nrn_mechanism_cache_instance _ml_real{_prop};
    auto* const _ml = &_ml_real;
    size_t const _iml{};
    assert(_nrn_mechanism_get_num_vars(_prop) == 21);
 	/*initialize range parameters*/
 	gamma = _parm_default[0]; /* 30 */
 	eta = _parm_default[1]; /* 0 */
 	gkbar = _parm_default[2]; /* 0.75 */
 	deterministic = _parm_default[3]; /* 0 */
 	 assert(_nrn_mechanism_get_num_vars(_prop) == 21);
 	_nrn_mechanism_access_dparam(_prop) = _ppvar;
 	/*connect ionic variables to this model*/
 	_ppvar[4] = _nrn_mechanism_get_area_handle(nrn_alloc_node_);
 prop_ion = need_memb(_k_sym);
 nrn_promote(prop_ion, 0, 1);
 	_ppvar[0] = _nrn_mechanism_get_param_handle(prop_ion, 0); /* ek */
 	_ppvar[1] = _nrn_mechanism_get_param_handle(prop_ion, 3); /* ik */
 	_ppvar[2] = _nrn_mechanism_get_param_handle(prop_ion, 4); /* _ion_dikdv */
 
}
 static void _initlists();
 extern Symbol* hoc_lookup(const char*);
extern void _nrn_thread_reg(int, int, void(*)(Datum*));
void _nrn_thread_table_reg(int, nrn_thread_table_check_t);
extern void hoc_register_tolerance(int, HocStateTolerance*, Symbol***);
extern void _cvode_abstol( Symbol**, double*, int);

 extern "C" void _StochKv_reg() {
	int _vectorized = 0;
  _initlists();
 	ion_reg("k", -10000.);
 	_k_sym = hoc_lookup("k_ion");
 	register_mech(_mechanism, nrn_alloc,nrn_cur, nrn_jacob, nrn_state, nrn_init, hoc_nrnpointerindex, 0);
 _mechtype = nrn_get_mechtype(_mechanism[1]);
 hoc_register_parm_default(_mechtype, &_parm_default);
         hoc_register_npy_direct(_mechtype, npy_direct_func_proc);
     _nrn_setdata_reg(_mechtype, _setdata);
 #if NMODL_TEXT
  register_nmodl_text_and_filename(_mechtype);
#endif
   _nrn_mechanism_register_data_fields(_mechtype,
                                       _nrn_mechanism_field<double>{"gamma"} /* 0 */,
                                       _nrn_mechanism_field<double>{"eta"} /* 1 */,
                                       _nrn_mechanism_field<double>{"gkbar"} /* 2 */,
                                       _nrn_mechanism_field<double>{"deterministic"} /* 3 */,
                                       _nrn_mechanism_field<double>{"ik"} /* 4 */,
                                       _nrn_mechanism_field<double>{"gk"} /* 5 */,
                                       _nrn_mechanism_field<double>{"N"} /* 6 */,
                                       _nrn_mechanism_field<double>{"n"} /* 7 */,
                                       _nrn_mechanism_field<double>{"N0"} /* 8 */,
                                       _nrn_mechanism_field<double>{"N1"} /* 9 */,
                                       _nrn_mechanism_field<double>{"n0_n1"} /* 10 */,
                                       _nrn_mechanism_field<double>{"n1_n0"} /* 11 */,
                                       _nrn_mechanism_field<double>{"ek"} /* 12 */,
                                       _nrn_mechanism_field<double>{"scale_dens"} /* 13 */,
                                       _nrn_mechanism_field<double>{"n0_n1_new"} /* 14 */,
                                       _nrn_mechanism_field<double>{"Dn"} /* 15 */,
                                       _nrn_mechanism_field<double>{"DN0"} /* 16 */,
                                       _nrn_mechanism_field<double>{"DN1"} /* 17 */,
                                       _nrn_mechanism_field<double>{"Dn0_n1"} /* 18 */,
                                       _nrn_mechanism_field<double>{"Dn1_n0"} /* 19 */,
                                       _nrn_mechanism_field<double>{"_g"} /* 20 */,
                                       _nrn_mechanism_field<double*>{"_ion_ek", "k_ion"} /* 0 */,
                                       _nrn_mechanism_field<double*>{"_ion_ik", "k_ion"} /* 1 */,
                                       _nrn_mechanism_field<double*>{"_ion_dikdv", "k_ion"} /* 2 */,
                                       _nrn_mechanism_field<double*>{"rng", "pointer"} /* 3 */,
                                       _nrn_mechanism_field<double*>{"area", "area"} /* 4 */);
  hoc_register_prop_size(_mechtype, 21, 5);
  hoc_register_dparam_semantics(_mechtype, 0, "k_ion");
  hoc_register_dparam_semantics(_mechtype, 1, "k_ion");
  hoc_register_dparam_semantics(_mechtype, 2, "k_ion");
  hoc_register_dparam_semantics(_mechtype, 3, "pointer");
  hoc_register_dparam_semantics(_mechtype, 4, "area");
 	hoc_register_cvode(_mechtype, _ode_count, 0, 0, 0);
 
    hoc_register_var(hoc_scdoub, hoc_vdoub, hoc_intfunc);
 	ivoc_help("help ?1 StochKv /global/u2/h/hitesh/build_scratch/modfiles/StochKv.mod\n");
 hoc_register_limits(_mechtype, _hoc_parm_limits);
 hoc_register_units(_mechtype, _hoc_parm_units);
 }
 static double *_t_ntau;
 static double *_t_ninf;
 static double *_t_a;
 static double *_t_b;
 static double *_t_tadj;
static int _reset;
static const char *modelname = "skm95.mod  ";

static int error;
static int _ninits = 0;
static int _match_recurse=1;
static void _modl_cleanup(){ _match_recurse=1;}
static int ChkProb(double);
static int _f_trates(double);
static int setRNG();
static int states();
static int trates(double);
 static void _n_trates(double);
 
/*VERBATIM*/
#include <stdlib.h>
#include <stdio.h>
#include <math.h>

double nrn_random_pick(void* r);
void* nrn_random_arg(int argpos);

 
static int  states (  ) {
   trates ( _threadargscomma_ v ) ;
   P_a = strap ( _threadargscomma_ a * dt ) ;
   P_b = strap ( _threadargscomma_ b * dt ) ;
   ChkProb ( _threadargscomma_ P_a ) ;
   ChkProb ( _threadargscomma_ P_b ) ;
   n0_n1 = BnlDev ( _threadargscomma_ P_a , N0 ) ;
   n1_n0 = BnlDev ( _threadargscomma_ P_b , N1 ) ;
   N0 = strap ( _threadargscomma_ N0 - n0_n1 + n1_n0 ) ;
   N1 = N - N0 ;
    return 0; }
 
static void _hoc_states(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for states_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r = 1.;
 states (  );
 hoc_retpushx(_r);
}
 
static double _npy_states(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r = 1.;
 states (  );
 return(_r);
}
 static double _mfac_trates, _tmin_trates;
 static void _check_trates();
 static void _check_trates() {
  static int _maktable=1; int _i, _j, _ix = 0;
  double _xi, _tmax;
  static double _sav_dt;
  static double _sav_Ra;
  static double _sav_Rb;
  static double _sav_tha;
  static double _sav_qa;
  static double _sav_q10;
  static double _sav_temp;
  static double _sav_celsius;
  if (!usetable) {return;}
  if (_sav_dt != dt) { _maktable = 1;}
  if (_sav_Ra != Ra) { _maktable = 1;}
  if (_sav_Rb != Rb) { _maktable = 1;}
  if (_sav_tha != tha) { _maktable = 1;}
  if (_sav_qa != qa) { _maktable = 1;}
  if (_sav_q10 != q10) { _maktable = 1;}
  if (_sav_temp != temp) { _maktable = 1;}
  if (_sav_celsius != celsius) { _maktable = 1;}
  if (_maktable) { double _x, _dx; _maktable=0;
   _tmin_trates =  vmin ;
   _tmax =  vmax ;
   _dx = (_tmax - _tmin_trates)/199.; _mfac_trates = 1./_dx;
   for (_i=0, _x=_tmin_trates; _i < 200; _x += _dx, _i++) {
    _f_trates(_x);
    _t_ntau[_i] = ntau;
    _t_ninf[_i] = ninf;
    _t_a[_i] = a;
    _t_b[_i] = b;
    _t_tadj[_i] = tadj;
   }
   _sav_dt = dt;
   _sav_Ra = Ra;
   _sav_Rb = Rb;
   _sav_tha = tha;
   _sav_qa = qa;
   _sav_q10 = q10;
   _sav_temp = temp;
   _sav_celsius = celsius;
  }
 }

 static int trates(double _lv){ _check_trates();
 _n_trates(_lv);
 return 0;
 }

 static void _n_trates(double _lv){ int _i, _j;
 double _xi, _theta;
 if (!usetable) {
 _f_trates(_lv); return; 
}
 _xi = _mfac_trates * (_lv - _tmin_trates);
 if (std::isnan(_xi)) {
  ntau = _xi;
  ninf = _xi;
  a = _xi;
  b = _xi;
  tadj = _xi;
  return;
 }
 if (_xi <= 0.) {
 ntau = _t_ntau[0];
 ninf = _t_ninf[0];
 a = _t_a[0];
 b = _t_b[0];
 tadj = _t_tadj[0];
 return; }
 if (_xi >= 199.) {
 ntau = _t_ntau[199];
 ninf = _t_ninf[199];
 a = _t_a[199];
 b = _t_b[199];
 tadj = _t_tadj[199];
 return; }
 _i = (int) _xi;
 _theta = _xi - (double)_i;
 ntau = _t_ntau[_i] + _theta*(_t_ntau[_i+1] - _t_ntau[_i]);
 ninf = _t_ninf[_i] + _theta*(_t_ninf[_i+1] - _t_ninf[_i]);
 a = _t_a[_i] + _theta*(_t_a[_i+1] - _t_a[_i]);
 b = _t_b[_i] + _theta*(_t_b[_i+1] - _t_b[_i]);
 tadj = _t_tadj[_i] + _theta*(_t_tadj[_i+1] - _t_tadj[_i]);
 }

 
static int  _f_trates (  double _lv ) {
   tadj = pow( q10 , ( ( celsius - temp ) / ( 10.0 ) ) ) ;
   a = SigmoidRate ( _threadargscomma_ _lv , tha , Ra , qa ) ;
   a = a * tadj ;
   b = SigmoidRate ( _threadargscomma_ - _lv , - tha , Rb , qa ) ;
   b = b * tadj ;
   ntau = 1.0 / ( a + b ) ;
   ninf = a * ntau ;
    return 0; }
 
static void _hoc_trates(void) {
  double _r;
     _r = 1.;
 trates (  *getarg(1) );
 hoc_retpushx(_r);
}
 
static double _npy_trates(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
  _r = 1.;
 trates (  *getarg(1) );
 return(_r);
}
 
double SigmoidRate (  double _lv , double _lth , double _la , double _lq ) {
   double _lSigmoidRate;
  if ( fabs ( _lv - _lth ) > 1e-6 ) {
     _lSigmoidRate = _la * ( _lv - _lth ) / ( 1.0 - exp ( - ( _lv - _lth ) / _lq ) ) ;
      }
   else {
     _lSigmoidRate = _la * _lq ;
     }
   
return _lSigmoidRate;
 }
 
static void _hoc_SigmoidRate(void) {
  double _r;
    _r =  SigmoidRate (  *getarg(1) , *getarg(2) , *getarg(3) , *getarg(4) );
 hoc_retpushx(_r);
}
 
static double _npy_SigmoidRate(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r =  SigmoidRate (  *getarg(1) , *getarg(2) , *getarg(3) , *getarg(4) );
 return(_r);
}
 
double strap (  double _lx ) {
   double _lstrap;
 if ( _lx < 0.0 ) {
     _lstrap = 0.0 ;
     
/*VERBATIM*/
        fprintf (stderr,"skv.mod:strap: negative state");
 }
   else {
     _lstrap = _lx ;
     }
   
return _lstrap;
 }
 
static void _hoc_strap(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for strap_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r =  strap (  *getarg(1) );
 hoc_retpushx(_r);
}
 
static double _npy_strap(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r =  strap (  *getarg(1) );
 return(_r);
}
 
static int  ChkProb (  double _lp ) {
   if ( _lp < 0.0  || _lp > 1.0 ) {
     
/*VERBATIM*/
// ToDo: should be disabled during ForwardSkip and enabled right after
//    fprintf(stderr, "StochKv.mod:ChkProb: argument not a probability.\n");
 }
    return 0; }
 
static void _hoc_ChkProb(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for ChkProb_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r = 1.;
 ChkProb (  *getarg(1) );
 hoc_retpushx(_r);
}
 
static double _npy_ChkProb(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r = 1.;
 ChkProb (  *getarg(1) );
 return(_r);
}
 
static int  setRNG (  ) {
   
/*VERBATIM*/
    {
        /**
         * This function takes a NEURON Random object declared in hoc and makes it usable by this mod file.
         * Note that this method is taken from Brett paper as used by netstim.hoc and netstim.mod
         * which points out that the Random must be in negexp(1) mode
         */
        void** pv = (void**)(&_p_rng);
        if( ifarg(1)) {
            *pv = nrn_random_arg(1);
        } else {
            *pv = (void*)0;
        }
    }
  return 0; }
 
static void _hoc_setRNG(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for setRNG_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r = 1.;
 setRNG (  );
 hoc_retpushx(_r);
}
 
static double _npy_setRNG(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r = 1.;
 setRNG (  );
 return(_r);
}
 
double urand (  ) {
   double _lurand;
 
/*VERBATIM*/
        /*
        :Supports separate independent but reproducible streams for
        : each instance. However, the corresponding hoc Random
        : distribution MUST be set to Random.uniform(0,1)
        */

        double value;
        value = nrn_random_pick(_p_rng);

        return(value);
 _lurand = value ;
   
return _lurand;
 }
 
static void _hoc_urand(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for urand_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r =  urand (  );
 hoc_retpushx(_r);
}
 
static double _npy_urand(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r =  urand (  );
 return(_r);
}
 
double brand (  double _lP , double _lN ) {
   double _lbrand;
 
/*VERBATIM*/
        /*
        :Supports separate independent but reproducible streams for
        : each instance. However, the corresponding hoc Random
        : distribution MUST be set to Random.uniform(0,1)
        */

        // Should probably be optimized
        double value = 0.0;
        int i;
        for (i = 0; i < _lN; i++) {
           if (nrn_random_pick(_p_rng) < _lP) {
              value = value + 1;
           }
        }
        return(value);

 _lbrand = value ;
   
return _lbrand;
 }
 
static void _hoc_brand(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for brand_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r =  brand (  *getarg(1) , *getarg(2) );
 hoc_retpushx(_r);
}
 
static double _npy_brand(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r =  brand (  *getarg(1) , *getarg(2) );
 return(_r);
}
 
/*VERBATIM*/
#define        PI 3.141592654
#define        r_ia     16807
#define        r_im     2147483647
#define        r_am     (1.0/r_im)
#define        r_iq     127773
#define        r_ir     2836
#define        r_ntab   32
#define        r_ndiv   (1+(r_im-1)/r_ntab)
#define        r_eps    1.2e-7
#define        r_rnmx   (1.0-r_eps)
 
/*VERBATIM*/
/* ---------------------------------------------------------------- */
/* gammln - compute natural log of gamma function of xx */
static double
gammln(double xx)
{
    double x,tmp,ser;
    static double cof[6]={76.18009173,-86.50532033,24.01409822,
        -1.231739516,0.120858003e-2,-0.536382e-5};
    int j;
    x=xx-1.0;
    tmp=x+5.5;
    tmp -= (x+0.5)*log(tmp);
    ser=1.0;
    for (j=0;j<=5;j++) {
        x += 1.0;
        ser += cof[j]/x;
    }
    return -tmp+log(2.50662827465*ser);
}
 
double BnlDev (  double _lppr , double _lnnr ) {
   double _lBnlDev;
 
/*VERBATIM*/
        int j;
        static int nold=(-1);
        double am,em,g,angle,p,bnl,sq,bt,y;
        static double pold=(-1.0),pc,plog,pclog,en,oldg;
        
        /* prepare to always ignore errors within this routine */
         
        
        p=(_lppr <= 0.5 ? _lppr : 1.0-_lppr);
        am=_lnnr*p;
        if (_lnnr < 25) {
            bnl=0.0;
            for (j=1;j<=_lnnr;j++)
                if (urand() < p) bnl += 1.0;
        }
        else if (am < 1.0) {
            g=exp(-am);
            bt=1.0;
            for (j=0;j<=_lnnr;j++) {
                bt *= urand();
                if (bt < g) break;
            }
            bnl=(j <= _lnnr ? j : _lnnr);
        }
        else {
            if (_lnnr != nold) {
                en=_lnnr;
                oldg=gammln(en+1.0);
                nold=_lnnr;
            }
            if (p != pold) {
                pc=1.0-p;
                 plog=log(p);
                pclog=log(pc);
                pold=p;
            }
            sq=sqrt(2.0*am*pc);
            do {
                do {
                    angle=PI*urand();
                        angle=PI*urand();
                    y=tan(angle);
                    em=sq*y+am;
                } while (em < 0.0 || em >= (en+1.0));
                em=floor(em);
                    bt=1.2*sq*(1.0+y*y)*exp(oldg-gammln(em+1.0) - 
                    gammln(en-em+1.0)+em*plog+(en-em)*pclog);
            } while (urand() > bt);
            bnl=em;
        }
        if (p != _lppr) bnl=_lnnr-bnl;
        
        /* recover error if changed during this routine, thus ignoring
            any errors during this routine */
       
        
        return bnl;
        
 _lBnlDev = bnl ;
   
return _lBnlDev;
 }
 
static void _hoc_BnlDev(void) {
  double _r;
  
  if(!_prop_id) {
    hoc_execerror("No data for BnlDev_StochKv. Requires prior call to setdata_StochKv and that the specified mechanism instance still be in existence.", NULL);
  } else {
    _setdata(_extcall_prop);
  }
   _r =  BnlDev (  *getarg(1) , *getarg(2) );
 hoc_retpushx(_r);
}
 
static double _npy_BnlDev(Prop* _prop) {
    double _r{0.0};
    neuron::legacy::set_globals_from_prop(_prop, _ml_real, _ml, _iml);
  _ppvar = _nrn_mechanism_access_dparam(_prop);
 _r =  BnlDev (  *getarg(1) , *getarg(2) );
 return(_r);
}
 
static int _ode_count(int _type){ hoc_execerror("StochKv", "cannot be used with CVODE"); return 0;}

static void initmodel() {
  int _i; double _save;_ninits++;
 _save = t;
 t = 0.0;
{
  N1 = N10;
  N0 = N00;
  n1_n0 = n1_n00;
  n0_n1 = n0_n10;
  n = n0;
 {
   eta = gkbar / gamma ;
   trates ( _threadargscomma_ v ) ;
   n = ninf ;
   scale_dens = gamma / area ;
   N = floor ( eta * area + 0.5 ) ;
   N1 = floor ( n * N + 0.5 ) ;
   N0 = N - N1 ;
   n0_n1 = 0.0 ;
   n1_n0 = 0.0 ;
   }
  _sav_indep = t; t = _save;

}
}

static void nrn_init(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type){
Node *_nd; double _v; int* _ni; int _cntml;
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto* const _vec_v = _nt->node_voltage_storage();
_ml = &_lmr;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
for (_iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
   _v = _vec_v[_ni[_iml]];
 v = _v;
  ek = _ion_ek;
 initmodel();
 }}

static double _nrn_current(double _v){double _current=0.;v=_v;{ {
   gk = ( strap ( _threadargscomma_ N1 ) * scale_dens * tadj ) ;
   ik = 1e-4 * gk * ( v - ek ) ;
   }
 _current += ik;

} return _current;
}

static void nrn_cur(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type){
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto const _vec_rhs = _nt->node_rhs_storage();
auto const _vec_sav_rhs = _nt->node_sav_rhs_storage();
auto const _vec_v = _nt->node_voltage_storage();
Node *_nd; int* _ni; double _rhs, _v; int _cntml;
_ml = &_lmr;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
for (_iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
   _v = _vec_v[_ni[_iml]];
  ek = _ion_ek;
 auto const _g_local = _nrn_current(_v + .001);
 	{ double _dik;
  _dik = ik;
 _rhs = _nrn_current(_v);
  _ion_dikdv += (_dik - ik)/.001 ;
 	}
 _g = (_g_local - _rhs)/.001;
  _ion_ik += ik ;
	 _vec_rhs[_ni[_iml]] -= _rhs;
 
}}

static void nrn_jacob(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto const _vec_d = _nt->node_d_storage();
auto const _vec_sav_d = _nt->node_sav_d_storage();
auto* const _ml = &_lmr;
Node *_nd; int* _ni; int _iml, _cntml;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
for (_iml = 0; _iml < _cntml; ++_iml) {
  _vec_d[_ni[_iml]] += _g;
 
}}

static void nrn_state(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type){
Node *_nd; double _v = 0.0; int* _ni; int _cntml;
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto* const _vec_v = _nt->node_voltage_storage();
_ml = &_lmr;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
for (_iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
 _nd = _ml_arg->_nodelist[_iml];
   _v = _vec_v[_ni[_iml]];
 v=_v;
{
  ek = _ion_ek;
 { error =  states();
 if(error){
  std_cerr_stream << "at line 144 in file StochKv.mod:\n  \n";
  std_cerr_stream << _ml << ' ' << _iml << '\n';
  abort_run(error);
}
 } }}

}

static void terminal(){}

static void _initlists() {
 int _i; static int _first = 1;
  if (!_first) return;
   _t_ntau = makevector(200*sizeof(double));
   _t_ninf = makevector(200*sizeof(double));
   _t_a = makevector(200*sizeof(double));
   _t_b = makevector(200*sizeof(double));
   _t_tadj = makevector(200*sizeof(double));
_first = 0;
}

#if NMODL_TEXT
static void register_nmodl_text_and_filename(int mech_type) {
    const char* nmodl_filename = "/global/u2/h/hitesh/build_scratch/modfiles/StochKv.mod";
    const char* nmodl_file_text = 
  "TITLE skm95.mod  \n"
  " \n"
  "COMMENT\n"
  "----------------------------------------------------------------\n"
  "Stochastic version of the K channel mechanism kd3h5.mod by\n"
  "Z. Mainen in Mainen & Sejnowski 95.\n"
  "\n"
  "This represents a potassium channel, with Hodgkin-Huxley like kinetics,\n"
  "based on the gates model, assuming stochastic opening and closing.\n"
  "\n"
  "Kinetic rates based roughly on Sah et al. and Hamill et al. (1991)\n"
  "The main kinetic difference from the standard H-H model (shh.mod) is \n"
  "that the K+ kinetic is different, not n^4, but just n, \n"
  "and the activation curves are different.\n"
  "\n"
  "The rate functions are adapted directly from the Kd3h5.mod file\n"
  "by Zach Mainen.\n"
  "\n"
  "The stochastic model is as following:\n"
  "\n"
  "Potassium\n"
  "\n"
  "       = alpha_n =>      \n"
  "   [N0]             [N1]\n"
  "      <= beta_n =      \n"
  "\n"
  "\n"
  "The model keeps track on the number of channels in each state, and \n"
  "uses a binomial distribution to update these number.\n"
  "\n"
  "Jan 1999, Mickey London, Hebrew University, mikilon@lobster.ls.huji.ac.il\n"
  "        Peter N. Steinmetz, Caltech, peter@klab.caltech.edu\n"
  "14 Sep 99 PNS. Added deterministic flag.\n"
  "19 May 2002 Kamran Diba.  Changed gamma and deterministic from GLOBAL to RANGE.\n"
  "23 Nov 2011 Werner Van Geit @ BBP. Changed the file so that it can use the neuron random number generator. Tuned voltage dependence\n"
  "----------------------------------------------------------------\n"
  "ENDCOMMENT\n"
  "\n"
  "INDEPENDENT {t FROM 0 TO 1 WITH 1 (ms)}\n"
  "\n"
  "NEURON {\n"
  "    SUFFIX StochKv\n"
  "    USEION k READ ek WRITE ik\n"
  "    RANGE N,eta, gk, gamma, deterministic, gkbar, ik\n"
  "    GLOBAL ninf, ntau,a,b,P_a,P_b\n"
  "    GLOBAL Ra, Rb\n"
  "    GLOBAL vmin, vmax, q10, temp, tadj\n"
  "    POINTER rng\n"
  "}\n"
  "\n"
  "UNITS {\n"
  "    (mA) = (milliamp)\n"
  "    (mV) = (millivolt)\n"
  "    (pS) = (picosiemens)\n"
  "    (S) = (siemens)\n"
  "    (um) = (micron)\n"
  "} \n"
  "\n"
  "PARAMETER {\n"
  "    v           (mV)\n"
  "    dt      (ms)\n"
  "    area    (um2)\n"
  "    \n"
  "    gamma  =  30          (pS)\n"
  "    eta              (1/um2)\n"
  "    gkbar = .75      (S/cm2)\n"
  "    \n"
  "    tha  = -40   (mV)        : v 1/2 for inf\n"
  "    qa   = 9            : inf slope     \n"
  "    Ra   = 0.02 (/ms)       : max act rate\n"
  "    Rb   = 0.002    (/ms)       : max deact rate\n"
  "    \n"
  "    celsius (degC)\n"
  "    temp = 23 (degC)   : original temperature for kinetic set\n"
  "    q10 = 2.3               : temperature sensitivity\n"
  "    \n"
  "    deterministic = 0   : if non-zero, will use deterministic version\n"
  "    vmin = -120 (mV)    : range to construct tables for\n"
  "    vmax = 100  (mV)\n"
  "} \n"
  "\n"
  "ASSIGNED {\n"
  "    a       (/ms)\n"
  "    b       (/ms)\n"
  "    ik      (mA/cm2)\n"
  "    gk      (S/cm2)\n"
  "    ek      (mV)\n"
  "    ninf        : steady-state value\n"
  "    ntau (ms)   : time constant for relaxation\n"
  "    tadj\n"
  "\n"
  "    N \n"
  "    scale_dens (pS/um2) \n"
  "    P_a     : probability of one channel making alpha transition\n"
  "    P_b     : probability of one channel making beta transition\n"
  "\n"
  "    rng\n"
  "\n"
  "    n0_n1_new\n"
  "\n"
  "}\n"
  "\n"
  "\n"
  "STATE {\n"
  "    n         : state variable of deterministic description\n"
  "    N0 N1       : N states populations\n"
  "    n0_n1 n1_n0 : number of channels moving from one state to the other \n"
  "}\n"
  "\n"
  "COMMENT\n"
  "The Verbatim block is needed to generate random nos. from a uniform distribution between 0 and 1 \n"
  "for comparison with Pr to decide whether to activate the synapse or not\n"
  "ENDCOMMENT\n"
  "   \n"
  "VERBATIM\n"
  "#include <stdlib.h>\n"
  "#include <stdio.h>\n"
  "#include <math.h>\n"
  "\n"
  "double nrn_random_pick(void* r);\n"
  "void* nrn_random_arg(int argpos);\n"
  "\n"
  "ENDVERBATIM\n"
  ": ----------------------------------------------------------------\n"
  ": initialization\n"
  "INITIAL { \n"
  "    eta = gkbar / gamma\n"
  "    trates(v)\n"
  "    n = ninf\n"
  "    scale_dens = gamma/area\n"
  "    N = floor(eta*area + 0.5)\n"
  "    \n"
  "    N1 = floor(n * N + 0.5)\n"
  "    N0 = N-N1       : any round off into non-conducting state\n"
  "    \n"
  "    n0_n1 = 0\n"
  "    n1_n0 = 0\n"
  "}\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": Breakpoint for each integration step\n"
  "BREAKPOINT {\n"
  "  SOLVE states\n"
  "  \n"
  "  gk =  (strap(N1) * scale_dens * tadj)\n"
  "  \n"
  "  ik = 1e-4 * gk * (v - ek)\n"
  "} \n"
  "\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": states - updates number of channels in each state\n"
  "PROCEDURE states() {\n"
  "\n"
  "    trates(v)\n"
  "    \n"
  "    P_a = strap(a*dt)\n"
  "    P_b = strap(b*dt)\n"
  "\n"
  "    : check that will represent probabilities when used\n"
  "    ChkProb( P_a)\n"
  "    ChkProb( P_b)\n"
  "    \n"
  "    : transitions\n"
  "    n0_n1 = BnlDev(P_a, N0)\n"
  "    n1_n0 = BnlDev(P_b, N1)\n"
  "\n"
  "    : move the channels\n"
  "    N0    = strap(N0 - n0_n1 + n1_n0)\n"
  "    N1    = N - N0\n"
  "}\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": trates - compute rates, using table if possible\n"
  "PROCEDURE trates(v (mV)) {     \n"
  "    TABLE ntau, ninf, a, b, tadj\n"
  "    DEPEND dt, Ra, Rb, tha, qa, q10, temp, celsius\n"
  "    FROM vmin TO vmax WITH 199\n"
  "    \n"
  "    tadj = q10 ^ ((celsius - temp)/(10 (K)))\n"
  "    a = SigmoidRate(v, tha, Ra, qa)\n"
  "    a = a * tadj\n"
  "    b = SigmoidRate(-v, -tha, Rb, qa)\n"
  "    b = b * tadj\n"
  "    ntau = 1/(a+b)\n"
  "    ninf = a*ntau\n"
  "}\n"
  "\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": SigmoidRate - Compute a sigmoid rate function given the \n"
  ": 50% point th, the slope q, and the amplitude a.\n"
  "FUNCTION SigmoidRate(v (mV),th (mV),a (1/ms),q) (1/ms){\n"
  "    UNITSOFF\n"
  "    if (fabs(v-th) > 1e-6 ) {\n"
  "        SigmoidRate = a * (v - th) / (1 - exp(-(v - th)/q))\n"
  "    UNITSON\n"
  "\n"
  "    } else {\n"
  "        SigmoidRate = a * q\n"
  "    }\n"
  "}   \n"
  "\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": sign trap - trap for negative values and replace with zero\n"
  "FUNCTION strap(x) {\n"
  "    if (x < 0) {\n"
  "        strap = 0\n"
  "VERBATIM\n"
  "        fprintf (stderr,\"skv.mod:strap: negative state\");\n"
  "ENDVERBATIM\n"
  "    } else {\n"
  "        strap = x\n"
  "    }\n"
  "}\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": ChkProb - Check that number represents a probability\n"
  "PROCEDURE ChkProb(p) {\n"
  "\n"
  "  if (p < 0.0 || p > 1.0) {\n"
  "    VERBATIM\n"
  "// ToDo: should be disabled during ForwardSkip and enabled right after\n"
  "//    fprintf(stderr, \"StochKv.mod:ChkProb: argument not a probability.\\n\");\n"
  "    ENDVERBATIM\n"
  "  }\n"
  "\n"
  "}\n"
  "\n"
  "PROCEDURE setRNG() {\n"
  "\n"
  "VERBATIM\n"
  "    {\n"
  "        /**\n"
  "         * This function takes a NEURON Random object declared in hoc and makes it usable by this mod file.\n"
  "         * Note that this method is taken from Brett paper as used by netstim.hoc and netstim.mod\n"
  "         * which points out that the Random must be in negexp(1) mode\n"
  "         */\n"
  "        void** pv = (void**)(&_p_rng);\n"
  "        if( ifarg(1)) {\n"
  "            *pv = nrn_random_arg(1);\n"
  "        } else {\n"
  "            *pv = (void*)0;\n"
  "        }\n"
  "    }\n"
  "ENDVERBATIM\n"
  "\n"
  "}\n"
  "\n"
  "FUNCTION urand() {\n"
  "\n"
  "VERBATIM\n"
  "        /*\n"
  "        :Supports separate independent but reproducible streams for\n"
  "        : each instance. However, the corresponding hoc Random\n"
  "        : distribution MUST be set to Random.uniform(0,1)\n"
  "        */\n"
  "\n"
  "        double value;\n"
  "        value = nrn_random_pick(_p_rng);\n"
  "\n"
  "        return(value);\n"
  "ENDVERBATIM\n"
  "\n"
  "        urand = value\n"
  "}\n"
  "\n"
  ": Returns random numbers drawn from a binomial distribution\n"
  "FUNCTION brand(P, N) {\n"
  "\n"
  "VERBATIM\n"
  "        /*\n"
  "        :Supports separate independent but reproducible streams for\n"
  "        : each instance. However, the corresponding hoc Random\n"
  "        : distribution MUST be set to Random.uniform(0,1)\n"
  "        */\n"
  "\n"
  "        // Should probably be optimized\n"
  "        double value = 0.0;\n"
  "        int i;\n"
  "        for (i = 0; i < _lN; i++) {\n"
  "           if (nrn_random_pick(_p_rng) < _lP) {\n"
  "              value = value + 1;\n"
  "           }\n"
  "        }\n"
  "        return(value);\n"
  "\n"
  "ENDVERBATIM\n"
  "\n"
  "        brand = value\n"
  "}\n"
  "\n"
  "VERBATIM\n"
  "#define        PI 3.141592654\n"
  "#define        r_ia     16807\n"
  "#define        r_im     2147483647\n"
  "#define        r_am     (1.0/r_im)\n"
  "#define        r_iq     127773\n"
  "#define        r_ir     2836\n"
  "#define        r_ntab   32\n"
  "#define        r_ndiv   (1+(r_im-1)/r_ntab)\n"
  "#define        r_eps    1.2e-7\n"
  "#define        r_rnmx   (1.0-r_eps)\n"
  "ENDVERBATIM\n"
  "\n"
  "VERBATIM\n"
  "/* ---------------------------------------------------------------- */\n"
  "/* gammln - compute natural log of gamma function of xx */\n"
  "static double\n"
  "gammln(double xx)\n"
  "{\n"
  "    double x,tmp,ser;\n"
  "    static double cof[6]={76.18009173,-86.50532033,24.01409822,\n"
  "        -1.231739516,0.120858003e-2,-0.536382e-5};\n"
  "    int j;\n"
  "    x=xx-1.0;\n"
  "    tmp=x+5.5;\n"
  "    tmp -= (x+0.5)*log(tmp);\n"
  "    ser=1.0;\n"
  "    for (j=0;j<=5;j++) {\n"
  "        x += 1.0;\n"
  "        ser += cof[j]/x;\n"
  "    }\n"
  "    return -tmp+log(2.50662827465*ser);\n"
  "}\n"
  "ENDVERBATIM\n"
  "\n"
  "\n"
  ": ----------------------------------------------------------------\n"
  ": BnlDev - draw a uniform deviate from the generator\n"
  "FUNCTION BnlDev (ppr, nnr) {\n"
  "\n"
  "VERBATIM\n"
  "        int j;\n"
  "        static int nold=(-1);\n"
  "        double am,em,g,angle,p,bnl,sq,bt,y;\n"
  "        static double pold=(-1.0),pc,plog,pclog,en,oldg;\n"
  "        \n"
  "        /* prepare to always ignore errors within this routine */\n"
  "         \n"
  "        \n"
  "        p=(_lppr <= 0.5 ? _lppr : 1.0-_lppr);\n"
  "        am=_lnnr*p;\n"
  "        if (_lnnr < 25) {\n"
  "            bnl=0.0;\n"
  "            for (j=1;j<=_lnnr;j++)\n"
  "                if (urand() < p) bnl += 1.0;\n"
  "        }\n"
  "        else if (am < 1.0) {\n"
  "            g=exp(-am);\n"
  "            bt=1.0;\n"
  "            for (j=0;j<=_lnnr;j++) {\n"
  "                bt *= urand();\n"
  "                if (bt < g) break;\n"
  "            }\n"
  "            bnl=(j <= _lnnr ? j : _lnnr);\n"
  "        }\n"
  "        else {\n"
  "            if (_lnnr != nold) {\n"
  "                en=_lnnr;\n"
  "                oldg=gammln(en+1.0);\n"
  "                nold=_lnnr;\n"
  "            }\n"
  "            if (p != pold) {\n"
  "                pc=1.0-p;\n"
  "                 plog=log(p);\n"
  "                pclog=log(pc);\n"
  "                pold=p;\n"
  "            }\n"
  "            sq=sqrt(2.0*am*pc);\n"
  "            do {\n"
  "                do {\n"
  "                    angle=PI*urand();\n"
  "                        angle=PI*urand();\n"
  "                    y=tan(angle);\n"
  "                    em=sq*y+am;\n"
  "                } while (em < 0.0 || em >= (en+1.0));\n"
  "                em=floor(em);\n"
  "                    bt=1.2*sq*(1.0+y*y)*exp(oldg-gammln(em+1.0) - \n"
  "                    gammln(en-em+1.0)+em*plog+(en-em)*pclog);\n"
  "            } while (urand() > bt);\n"
  "            bnl=em;\n"
  "        }\n"
  "        if (p != _lppr) bnl=_lnnr-bnl;\n"
  "        \n"
  "        /* recover error if changed during this routine, thus ignoring\n"
  "            any errors during this routine */\n"
  "       \n"
  "        \n"
  "        return bnl;\n"
  "        \n"
  "    ENDVERBATIM\n"
  "    BnlDev = bnl\n"
  "}  \n"
  "\n"
  ;
    hoc_reg_nmodl_filename(mech_type, nmodl_filename);
    hoc_reg_nmodl_text(mech_type, nmodl_file_text);
}
#endif
